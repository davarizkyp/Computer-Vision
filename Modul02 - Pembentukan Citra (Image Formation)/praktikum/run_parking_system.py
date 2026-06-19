import cv2
import os
import argparse
import csv
import json
from datetime import datetime
from plate_utils import detect_plate, gamma_correction, make_plate_id, save_plate


DEFAULT_INPUT = os.path.join(os.path.dirname(__file__), "image")
DEFAULT_OUTPUT = os.path.join(os.path.dirname(__file__), "output")
LOG_CSV = os.path.join(DEFAULT_OUTPUT, "parking_log.csv")
LOG_JSON = os.path.join(DEFAULT_OUTPUT, "parking_log.json")
LOG_XLSX = os.path.join(DEFAULT_OUTPUT, "parking_log.xlsx")


def load_log():
    if not os.path.exists(LOG_CSV):
        return []
    with open(LOG_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def append_log_row(row):
    os.makedirs(DEFAULT_OUTPUT, exist_ok=True)
    header = ['plate_id', 'timestamp', 'image_path', 'event', 'duration_s', 'waktu_masuk', 'estimasi_parkir', 'waktu_keluar', 'keterangan_keluar']
    newfile = not os.path.exists(LOG_CSV)
    try:
        with open(LOG_CSV, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=header)
            if newfile:
                writer.writeheader()
            # ensure all keys exist
            out = {k: row.get(k, '') for k in header}
            writer.writerow(out)
    except PermissionError:
        # fallback: write to alternate csv if original is locked (e.g., open in Excel)
        alt = LOG_CSV.replace('.csv', '_alt.csv')
        with open(alt, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=header)
            if not os.path.exists(alt) or os.path.getsize(alt) == 0:
                writer.writeheader()
            writer.writerow(row)

    # also update JSON (best-effort)
    try:
        data = load_log()
        data.append(row)
        with open(LOG_JSON, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    except Exception:
        pass
    # also update Excel (.xlsx) when openpyxl available
    try:
        from openpyxl import Workbook, load_workbook
        if not os.path.exists(LOG_XLSX):
            wb = Workbook()
            ws = wb.active
            ws.append(header)
            ws.append([row.get(h, '') for h in header])
            wb.save(LOG_XLSX)
        else:
            wb = load_workbook(LOG_XLSX)
            ws = wb.active
            ws.append([row.get(h, '') for h in header])
            wb.save(LOG_XLSX)
    except Exception:
        # ignore if openpyxl not installed or write fails
        pass


def manual_event(plate_id, event='entry', image_path='manual'):
    """Create a manual log entry (used by GUI buttons).
    Returns the created row dict.
    """
    os.makedirs(DEFAULT_OUTPUT, exist_ok=True)
    now = datetime.now()
    now_s = now.strftime('%Y-%m-%d %H:%M:%S')
    log_rows = load_log()
    duration = ''
    waktu_masuk = ''
    waktu_keluar = ''
    keterangan = ''
    estimasi = ''
    if event == 'exit':
        last = find_last_entry_event(log_rows, plate_id, event='entry')
        if last:
            try:
                t0 = datetime.strptime(last.get('timestamp', last.get('waktu_masuk', '')), '%Y-%m-%d %H:%M:%S')
                dur = (now - t0).total_seconds()
                duration = f"{dur:.0f}"
                waktu_masuk = last.get('timestamp', last.get('waktu_masuk', ''))
                waktu_keluar = now_s
                keterangan = 'manual exit'
            except Exception:
                duration = ''
    else:
        waktu_masuk = now_s

    row = {
        'plate_id': plate_id,
        'timestamp': now_s,
        'image_path': image_path,
        'event': event,
        'duration_s': duration,
        'waktu_masuk': waktu_masuk,
        'estimasi_parkir': estimasi,
        'waktu_keluar': waktu_keluar,
        'keterangan_keluar': keterangan,
    }
    append_log_row(row)
    return row


def find_last_entry(log_rows, plate_id):
    # cari event terakhir (any) untuk plate_id
    for r in reversed(log_rows):
        if r.get('plate_id') == plate_id:
            return r
    return None


def find_last_entry_event(log_rows, plate_id, event='entry'):
    # cari event tertentu (mis. last 'entry')
    for r in reversed(log_rows):
        if r.get('plate_id') == plate_id and r.get('event') == event:
            return r
    return None


def process_folder(input_dir, output_dir, gamma=1.5, exit_on_repeat=True):
    os.makedirs(output_dir, exist_ok=True)
    images = [p for p in os.listdir(input_dir) if p.lower().endswith(('.jpg', '.png', '.jpeg'))]
    images.sort()
    log_rows = load_log()

    for fn in images:
        path = os.path.join(input_dir, fn)
        process_image(path, output_dir, gamma, log_rows)

    print('\nSelesai. Log tersimpan di', LOG_CSV)


def process_files(file_list, output_dir, gamma=1.5):
    """Process a list of file paths instead of a folder."""
    os.makedirs(output_dir, exist_ok=True)
    log_rows = load_log()
    results = []
    for path in file_list:
        if not os.path.exists(path):
            print(f"Gagal membaca {path}")
            continue
        r = process_image(path, output_dir, gamma, log_rows)
        if r is not None:
            results.append(r)
    print('\nSelesai. Log tersimpan di', LOG_CSV)
    return results


def process_image(path, output_dir, gamma, log_rows, exit_on_repeat=True):
    """Process a single image file path (detect, save, log)."""
    fn = os.path.basename(path)
    img = cv2.imread(path)
    if img is None:
        print(f"Gagal membaca {path}")
        return
    plate, pts = detect_plate(img)
    if plate is None:
        print(f"[NO PLATE] {fn}")
        return

    plate_corr = plate
    plate_gamma = gamma_correction(plate_corr, gamma=gamma)
    plate_id = make_plate_id(plate_gamma)
    # overlay timestamp on saved plate
    from datetime import datetime as _dt
    ts = _dt.now().strftime('%Y-%m-%d %H:%M:%S')
    saved = save_plate(plate_gamma, plate_id, os.path.join(output_dir, 'plates'), timestamp=ts)

    now = datetime.now()
    now_s = now.strftime('%Y-%m-%d %H:%M:%S')

    # decide entry/exit based on last entry event
    last_entry = find_last_entry_event(log_rows, plate_id, event='entry')
    event = 'entry'
    duration = ''
    waktu_masuk = ''
    waktu_keluar = ''
    keterangan = ''
    estimasi = ''
    if last_entry is None:
        event = 'entry'
        waktu_masuk = now_s
        print(f"[ENTRY] {plate_id} - {fn} -> {saved}")
    else:
        # if previous entry exists and no exit after it, then this is an exit
        # compute duration
        try:
            t0 = datetime.strptime(last_entry.get('timestamp', last_entry.get('waktu_masuk', '')), '%Y-%m-%d %H:%M:%S')
            dur = (now - t0).total_seconds()
            event = 'exit'
            duration = f"{dur:.0f}"
            waktu_masuk = last_entry.get('timestamp', last_entry.get('waktu_masuk', ''))
            waktu_keluar = now_s
            keterangan = 'auto exit'
            print(f"[EXIT] {plate_id} stayed {duration}s - {fn} -> {saved}")
        except Exception:
            event = 'entry'
            waktu_masuk = now_s
            print(f"[ENTRY] {plate_id} (again) - {fn} -> {saved}")

    row = {
        'plate_id': plate_id,
        'timestamp': now_s,
        'image_path': os.path.relpath(saved, start=os.path.dirname(__file__)),
        'event': event,
        'duration_s': duration,
        'waktu_masuk': waktu_masuk,
        'estimasi_parkir': estimasi,
        'waktu_keluar': waktu_keluar,
        'keterangan_keluar': keterangan,
    }
    append_log_row(row)
    log_rows.append(row)
    # return structured result for UI
    return {
        'original_path': path,
        'saved': saved,
        'plate_id': plate_id,
        'event': event,
        'duration_s': duration,
        'plate_img': plate_gamma,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Prototype Sistem Parkir Cerdas (simulasi folder gambar)')
    parser.add_argument('--input', '-i', default=DEFAULT_INPUT, help='Folder input gambar CCTV (default: image/)')
    parser.add_argument('--output', '-o', default=DEFAULT_OUTPUT, help='Folder output untuk plates & log (default: output/)')
    parser.add_argument('--gamma', '-g', type=float, default=1.5, help='Gamma correction untuk enhancement')
    args = parser.parse_args()

    process_folder(args.input, args.output, gamma=args.gamma)
