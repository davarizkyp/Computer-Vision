"""
Sistem Parkir Cerdas Sederhana

Fitur:
 a. membaca gambar dari kamera CCTV (simulasi)
 b. mendeteksi dan crop area plat nomor
 c. mengoreksi perspektif plat agar tegak
 d. meningkatkan kontras dengan gamma correction
 e. menyimpan hasil crop dengan timestamp
 f. menampilkan log kendaraan masuk
 g. estimasi waktu parkir

Gunakan: jalankan `python run_parking_ui.py` dari folder proyek setelah
menginstall dependensi (lihat requirements.txt).
Integrasi percobaan (minimal 10 dari 20):
 - Transformasi geometri / Homography (proyeksi, warpPerspective)
 - Koreksi perspektif (Photo Rectifier)
 - Kontur & thresholding (Automated Document Scanner style)
 - Fotometri: Gamma correction
 - Remapping / warp (Custom Remap Effect)
 - Multi-scale analysis / Image Pyramid
 - Morphological operations (closing/opening)
 - Scale-invariant template matching ideas (deteksi area berdasarkan bentuk)
 - Interpolasi / resizing saat preprocessing dan saving
 - Adaptive thresholding + blob analysis (text-like structure detection)
"""

import threading
import os
import csv
import re
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk
from PIL import Image, ImageTk
import cv2
import tempfile
from datetime import datetime

from run_parking_system import process_folder, DEFAULT_INPUT, DEFAULT_OUTPUT, LOG_CSV
from run_parking_system import manual_event
from plate_utils import detect_plate, correct_perspective


class ParkingUI:
    def __init__(self, root):
        self.root = root
        self.root.title('Sistem Parkir Cerdas - GUI')
        # window size and style
        try:
            self.root.geometry('980x650')
            style = ttk.Style()
            # colorful theme
            try:
                style.theme_use('clam')
            except Exception:
                pass
            style.configure('TLabel', font=('Segoe UI', 10), background='#f0f8ff', foreground='#103f5f')
            style.configure('TButton', font=('Segoe UI', 10))
            style.configure('Accent.TButton', background='#ff8c42', foreground='#ffffff')
            style.map('Accent.TButton', background=[('active', '#ff6a00')])
        except Exception:
            pass
        pad = 8

        frm = ttk.Frame(root, padding=pad)
        frm.grid(sticky='nsew')
        try:
            root.configure(bg='#f0f8ff')
        except Exception:
            pass

        # Input folder
        ttk.Label(frm, text='Folder input:').grid(row=0, column=0, sticky='w')
        self.input_var = tk.StringVar(value=DEFAULT_INPUT)
        ttk.Entry(frm, textvariable=self.input_var, width=60).grid(row=0, column=1, sticky='w')
        ttk.Button(frm, text='Browse', command=self.browse_input).grid(row=0, column=2, sticky='w')

        # Output folder
        ttk.Label(frm, text='Folder output:').grid(row=1, column=0, sticky='w')
        self.output_var = tk.StringVar(value=DEFAULT_OUTPUT)
        ttk.Entry(frm, textvariable=self.output_var, width=60).grid(row=1, column=1, sticky='w')
        ttk.Button(frm, text='Browse', command=self.browse_output).grid(row=1, column=2, sticky='w')

        # Gamma
        ttk.Label(frm, text='Gamma:').grid(row=2, column=0, sticky='w')
        self.gamma_var = tk.DoubleVar(value=1.5)
        ttk.Entry(frm, textvariable=self.gamma_var, width=10).grid(row=2, column=1, sticky='w')

        # Run button
        self.run_btn = ttk.Button(frm, text='Run Processing', command=self.start_processing, style='Accent.TButton')
        self.run_btn.grid(row=2, column=2, sticky='e')

        # Log box
        ttk.Label(frm, text='Activity log:').grid(row=3, column=0, sticky='w', pady=(10,0))
        self.log_text = tk.Text(frm, width=80, height=12, state='disabled', bg='#ffffff')
        self.log_text.grid(row=4, column=0, columnspan=3, pady=(0,10))

        # Plates list
        ttk.Label(frm, text='Detected plates:').grid(row=8, column=0, sticky='w')
        self.plates_lb = tk.Listbox(frm, width=60, height=8, bg='#fffaf0')
        self.plates_lb.grid(row=9, column=0, columnspan=2, sticky='w')
        ttk.Button(frm, text='Refresh list', command=self.refresh_plates).grid(row=9, column=2, sticky='w')
        ttk.Button(frm, text='Show selected', command=self.show_selected_plate).grid(row=9, column=1, sticky='e')

        # Parking log table (CSV-backed)
        ttk.Label(frm, text='Riwayat Parkir (log):').grid(row=4, column=0, sticky='w', pady=(12,0))
        self.log_frame = ttk.Frame(frm)
        self.log_frame.grid(row=5, column=0, columnspan=3, sticky='nsew')
        # Treeview
        cols = ('waktu_masuk', 'waktu_keluar', 'plate_id', 'event', 'duration_s', 'estimasi_parkir', 'keterangan_keluar', 'image_path')
        self.tree = ttk.Treeview(self.log_frame, columns=cols, show='headings', height=8)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=120 if c!='image_path' else 300, anchor='w')
        vsb = ttk.Scrollbar(self.log_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscroll=vsb.set)
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        ttk.Button(frm, text='Refresh Log', command=self.load_log_table).grid(row=4, column=2, sticky='e')

        # Action buttons
        ttk.Button(frm, text='Choose & Process Files...', command=self.choose_and_process, style='Accent.TButton').grid(row=3, column=2, sticky='w')
        ttk.Button(frm, text='Preview detection', command=self.preview_detection, style='Accent.TButton').grid(row=3, column=1, sticky='w')
        ttk.Button(frm, text='Use Camera', command=self.use_camera, style='Accent.TButton').grid(row=3, column=0, sticky='w')

        # Manual log buttons (enabled when a plate is detected/previewed)
        self.manual_frame = ttk.Frame(frm)
        self.manual_frame.grid(row=10, column=0, columnspan=3, pady=(8,0), sticky='w')
        ttk.Label(self.manual_frame, text='Manual Log:').grid(row=0, column=0, sticky='w')
        self.btn_masuk = ttk.Button(self.manual_frame, text='Masuk', command=self._manual_masuk, state='disabled', style='Accent.TButton')
        self.btn_masuk.grid(row=0, column=1, padx=6)
        self.btn_keluar = ttk.Button(self.manual_frame, text='Keluar', command=self._manual_keluar, state='disabled', style='Accent.TButton')
        self.btn_keluar.grid(row=0, column=2, padx=6)
        self.last_detected_plate = None

        # fill initial
        self.refresh_plates()
        # load initial log table
        try:
            self.load_log_table()
        except Exception:
            pass

    def browse_input(self):
        d = filedialog.askdirectory(initialdir=self.input_var.get() or '.')
        if d:
            self.input_var.set(d)

    def browse_output(self):
        d = filedialog.askdirectory(initialdir=self.output_var.get() or '.')
        if d:
            self.output_var.set(d)

    def append_log(self, text):
        self.log_text.config(state='normal')
        self.log_text.insert('end', text + '\n')
        self.log_text.see('end')
        self.log_text.config(state='disabled')

    def _normalize_plate(self, plate_img):
        # Ensure plate is wider than tall — rotate if necessary
        try:
            h, w = plate_img.shape[:2]
            if h > w:
                return cv2.rotate(plate_img, cv2.ROTATE_90_CLOCKWISE)
        except Exception:
            pass
        return plate_img

    def _ocr_plate(self, plate_img):
        # Try OCR via pytesseract if available; return cleaned plate string or None
        try:
            import pytesseract
        except Exception:
            return None
        try:
            gray = cv2.cvtColor(plate_img, cv2.COLOR_BGR2GRAY)
            # upscale small crops for better OCR
            h, w = gray.shape[:2]
            scale = 1
            if w < 300:
                scale = int(300.0 / max(1, w))
            if scale > 1:
                gray = cv2.resize(gray, (w*scale, h*scale), interpolation=cv2.INTER_CUBIC)
            # try a few preprocessing variants and psm modes
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
            gray_clahe = clahe.apply(gray)
            _, th_otsu = cv2.threshold(gray_clahe, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            # try a mild blur + adaptive threshold as alternative
            blur = cv2.bilateralFilter(gray, 5, 75, 75)
            th_adapt = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
            candidates = [th_otsu, th_adapt]
            psm_modes = ['--psm 7', '--psm 6', '--psm 8']
            best_text = None
            best_conf = -1
            for img in candidates:
                for psm in psm_modes:
                    config = f'{psm} -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
                    try:
                        data = pytesseract.image_to_data(img, config=config, output_type=pytesseract.Output.DICT)
                    except Exception:
                        continue
                    texts = []
                    confs = []
                    for i, txt in enumerate(data.get('text', [])):
                        t = re.sub('[^A-Z0-9]', '', str(txt).upper())
                        conf = -1
                        try:
                            conf = int(data.get('conf', [])[i])
                        except Exception:
                            conf = -1
                        if t:
                            texts.append(t)
                            confs.append(conf)
                    if texts:
                        joined = ''.join(texts)
                        avg_conf = sum([c for c in confs if c>=0]) / max(1, len([c for c in confs if c>=0]))
                        if len(joined) >= 4 and avg_conf > 20 and avg_conf > best_conf:
                            best_text = joined
                            best_conf = avg_conf
            if best_text:
                return best_text
        except Exception:
            return None
        return None

    def start_processing(self):
        input_dir = self.input_var.get()
        output_dir = self.output_var.get()
        gamma = float(self.gamma_var.get())
        if not os.path.isdir(input_dir):
            messagebox.showerror('Error', 'Folder input tidak ditemukan')
            return
        os.makedirs(output_dir, exist_ok=True)
        self.run_btn.config(state='disabled')
        self.append_log(f'Starting processing: input={input_dir}, output={output_dir}, gamma={gamma}')
        t = threading.Thread(target=self._run_thread, args=(input_dir, output_dir, gamma), daemon=True)
        t.start()

    def _run_thread(self, input_dir, output_dir, gamma):
        try:
            process_folder(input_dir, output_dir, gamma=gamma)
            self.append_log('Processing finished')
        except Exception as e:
            self.append_log('Error: ' + str(e))
        finally:
            self.run_btn.config(state='normal')
            self.refresh_plates()
            self.root.after(0, self.load_log_table)

    def add_files(self):
        # removed - use choose_and_process instead
        pass

    def process_selected(self):
        # removed - use choose_and_process instead
        pass

    def choose_and_process(self):
        files = filedialog.askopenfilenames(initialdir=self.input_var.get() or '.',
                                            filetypes=[('Images', '*.png;*.jpg;*.jpeg')])
        if not files:
            return
        output_dir = self.output_var.get()
        gamma = float(self.gamma_var.get())
        self.append_log(f'Processing chosen files: {len(files)} item(s)')
        self.run_btn.config(state='disabled')
        t = threading.Thread(target=self._run_files_thread, args=(list(files), output_dir, gamma), daemon=True)
        t.start()

    def use_camera(self):
        # capture one frame from default camera and process it
        output_dir = self.output_var.get()
        os.makedirs(output_dir, exist_ok=True)
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if not cap or not cap.isOpened():
            messagebox.showerror('Camera error', 'Tidak dapat membuka kamera')
            return
        ret, frame = cap.read()
        cap.release()
        if not ret or frame is None:
            messagebox.showerror('Camera error', 'Gagal menangkap frame dari kamera')
            return
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        tmp_path = os.path.join(output_dir, f'camera_capture_{ts}.png')
        try:
            cv2.imwrite(tmp_path, frame)
        except Exception as e:
            messagebox.showerror('Camera error', f'Gagal menyimpan gambar: {e}')
            return
        self.append_log(f'Captured camera frame to {tmp_path}')
        self.run_btn.config(state='disabled')
        t = threading.Thread(target=self._run_files_thread, args=([tmp_path], output_dir, float(self.gamma_var.get())), daemon=True)
        t.start()

    def select_plate_dialog(self, title='Pilih plat', prompt='Pilih plat dari daftar:'):
        # Show a dialog with list of plate IDs from LOG_CSV or plates folder
        plates = []
        try:
            if os.path.exists(LOG_CSV):
                with open(LOG_CSV, newline='', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        pid = row.get('plate_id') or row.get('plate')
                        if pid and pid not in plates:
                            plates.append(pid)
        except Exception:
            plates = []
        if not plates:
            # fallback to filenames in plates folder
            try:
                plates_dir = os.path.join(self.output_var.get(), 'plates')
                if os.path.isdir(plates_dir):
                    for f in sorted(os.listdir(plates_dir)):
                        name = os.path.splitext(f)[0]
                        m = re.match(r'plate_([0-9a-fA-F]+)', name)
                        if m:
                            pid = m.group(1)
                        else:
                            pid = name
                        if pid not in plates:
                            plates.append(pid)
            except Exception:
                pass
        if not plates:
            return None
        sel = {'value': None}
        dlg = tk.Toplevel(self.root)
        dlg.title(title)
        ttk.Label(dlg, text=prompt).pack(padx=8, pady=6)
        lb = tk.Listbox(dlg, width=50, height=8)
        lb.pack(padx=8, pady=6)
        for p in plates:
            lb.insert('end', p)
        def ok():
            s = lb.curselection()
            if s:
                sel['value'] = lb.get(s[0])
            dlg.destroy()
        def cancel():
            dlg.destroy()
        btnf = ttk.Frame(dlg)
        btnf.pack(pady=6)
        ttk.Button(btnf, text='OK', command=ok).pack(side='left', padx=6)
        ttk.Button(btnf, text='Cancel', command=cancel).pack(side='left', padx=6)
        dlg.transient(self.root)
        dlg.grab_set()
        self.root.wait_window(dlg)
        return sel.get('value')

    def _run_files_thread(self, files, output_dir, gamma):
        try:
            from run_parking_system import process_files
            results = process_files(files, output_dir, gamma=gamma)
            if results:
                for r in results:
                    # normalize orientation and run OCR if plate image exists
                    plate_img = r.get('plate_img')
                    if plate_img is not None:
                        try:
                            plate_img = self._normalize_plate(plate_img)
                            r['plate_img'] = plate_img
                            if not r.get('plate_text'):
                                pt = self._ocr_plate(plate_img)
                                if pt:
                                    r['plate_text'] = pt
                                    # prefer using OCR text as id
                                    r['plate_id'] = pt
                        except Exception:
                            pass
                    display_id = r.get('plate_text') or r.get('plate_id') or ''
                    # ensure saved crop is upright on disk
                    saved_path = r.get('saved')
                    try:
                        if saved_path and os.path.exists(saved_path):
                            im_cv = cv2.imread(saved_path)
                            if im_cv is not None:
                                h, w = im_cv.shape[:2]
                                if h > w:
                                    im_cv_rot = cv2.rotate(im_cv, cv2.ROTATE_90_CLOCKWISE)
                                    cv2.imwrite(saved_path, im_cv_rot)
                                    self.append_log(f"Rotated saved crop upright: {saved_path}")
                    except Exception:
                        pass
                    self.append_log(f"Processed: {r.get('original_path','?')} -> {r.get('saved','?')} ({r.get('event','')}) id={display_id}")
                    # schedule UI preview on main thread
                    self.root.after(0, lambda rr=r: self._show_processed_preview(rr))
            else:
                self.append_log('No plates detected in selected files')
        except Exception as e:
            self.append_log('Error: ' + str(e))
        finally:
            self.run_btn.config(state='normal')
            self.refresh_plates()
            self.root.after(0, self.load_log_table)

    def _show_processed_preview(self, result):
        # result contains original_path, saved, plate_img, plate_id, event, duration_s
        try:
            top = tk.Toplevel(self.root)
            top.title(os.path.basename(result['saved']))
            from PIL import Image, ImageTk
            # left: original
            im0 = Image.open(result['original_path'])
            im0.thumbnail((480, 360), Image.LANCZOS)
            ph0 = ImageTk.PhotoImage(im0)
            lbl0 = ttk.Label(top, image=ph0)
            lbl0.image = ph0
            lbl0.grid(row=0, column=0, padx=5, pady=5)

            # right: processed plate (from numpy)
            plate = result.get('plate_img')
            if plate is not None:
                # convert BGR to RGB
                import cv2
                plate = self._normalize_plate(plate)
                plate_rgb = cv2.cvtColor(plate, cv2.COLOR_BGR2RGB)
                im_plate = Image.fromarray(plate_rgb)
                im_plate.thumbnail((320, 240), Image.LANCZOS)
                ph1 = ImageTk.PhotoImage(im_plate)
                lbl1 = ttk.Label(top, image=ph1)
                lbl1.image = ph1
                lbl1.grid(row=0, column=1, padx=5, pady=5)
            else:
                ttk.Label(top, text='No plate image').grid(row=0, column=1)

            # bottom: info text
            id_text = result.get('plate_text') or result.get('plate_id') or ''
            info = f"Plat: {id_text}\nEvent: {result.get('event','')}\nSaved: {result.get('saved','')}"
            ttk.Label(top, text=info).grid(row=1, column=0, columnspan=2, pady=(0,8))
            # register last detected for manual logging
            try:
                self.last_detected_plate = result.get('plate_text') or result.get('plate_id')
                self.btn_masuk.config(state='normal')
                self.btn_keluar.config(state='normal')
            except Exception:
                pass
        except Exception as e:
            self.append_log('Preview error: ' + str(e))

    def preview_detection(self):
        file = filedialog.askopenfilename(initialdir=self.input_var.get() or '.',
                                          filetypes=[('Images', '*.png;*.jpg;*.jpeg')])
        if not file:
            return
        try:
            img = cv2.imread(file)
            if img is None:
                messagebox.showerror('Error', 'Gagal membuka gambar')
                return
            plate, pts = detect_plate(img)
            # draw overlay on original
            vis = img.copy()
            if pts is not None:
                pts_int = pts.astype(int)
                cv2.polylines(vis, [pts_int], isClosed=True, color=(0,255,0), thickness=3)
            # show in new window
            top = tk.Toplevel(self.root)
            top.title('Detection preview')
            # left: original with overlay
            from PIL import Image, ImageTk
            vis_rgb = cv2.cvtColor(vis, cv2.COLOR_BGR2RGB)
            im_vis = Image.fromarray(vis_rgb)
            im_vis.thumbnail((640,480), Image.LANCZOS)
            ph1 = ImageTk.PhotoImage(im_vis)
            lbl1 = ttk.Label(top, image=ph1)
            lbl1.image = ph1
            lbl1.grid(row=0, column=0)

            # right: warped plate if exists
            if plate is not None:
                plate = self._normalize_plate(plate)
                # try OCR to read plate text
                plate_text = self._ocr_plate(plate)
                plate_rgb = cv2.cvtColor(plate, cv2.COLOR_BGR2RGB)
                im_plate = Image.fromarray(plate_rgb)
                im_plate.thumbnail((320,240), Image.LANCZOS)
                ph2 = ImageTk.PhotoImage(im_plate)
                lbl2 = ttk.Label(top, image=ph2)
                lbl2.image = ph2
                lbl2.grid(row=0, column=1)
                # enable manual buttons and store recognized text (fallback to None)
                try:
                    self.last_detected_plate = plate_text
                    self.btn_masuk.config(state='normal')
                    self.btn_keluar.config(state='normal')
                except Exception:
                    pass
            else:
                ttk.Label(top, text='Plate not detected').grid(row=0, column=1)
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def load_log_table(self):
        # populate treeview from LOG_CSV
        try:
            for r in self.tree.get_children():
                self.tree.delete(r)
            if not os.path.exists(LOG_CSV):
                return
            with open(LOG_CSV, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    vals = (
                        row.get('waktu_masuk',''), row.get('waktu_keluar',''), row.get('plate_id',''),
                        row.get('event',''), row.get('duration_s',''), row.get('estimasi_parkir',''),
                        row.get('keterangan_keluar',''), row.get('image_path','')
                    )
                    self.tree.insert('', 'end', values=vals)
        except Exception as e:
            self.append_log('Load log error: ' + str(e))

    def refresh_plates(self):
        self.plates_lb.delete(0, 'end')
        plates_dir = os.path.join(self.output_var.get(), 'plates')
        if not os.path.isdir(plates_dir):
            return
        files = [f for f in os.listdir(plates_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        files.sort()
        for f in files:
            self.plates_lb.insert('end', os.path.join(plates_dir, f))

    def show_selected_plate(self):
        sel = self.plates_lb.curselection()
        if not sel:
            messagebox.showinfo('Info', 'Pilih plate dulu')
            return
        path = self.plates_lb.get(sel[0])
        if not os.path.exists(path):
            messagebox.showerror('Error', 'File tidak ditemukan')
            return
        top = tk.Toplevel(self.root)
        top.title(os.path.basename(path))
        img = Image.open(path)
        w, h = img.size
        maxw = 800
        if w > maxw:
            img = img.resize((maxw, int(h * maxw / w)), Image.LANCZOS)
        ph = ImageTk.PhotoImage(img)
        lbl = ttk.Label(top, image=ph)
        lbl.image = ph
        lbl.pack()

    def show_log_csv(self):
        if not os.path.exists(LOG_CSV):
            messagebox.showinfo('Info', 'Log CSV belum ada')
            return
        top = tk.Toplevel(self.root)
        top.title('Parking log')
        text = tk.Text(top, width=100, height=30)
        text.pack()
        with open(LOG_CSV, newline='', encoding='utf-8') as f:
            text.insert('end', f.read())

    def _manual_masuk(self):
        plate = self.last_detected_plate
        if not plate:
            # let user pick from recent plates instead of typing
            plate = self.select_plate_dialog(title='Pilih plat untuk masuk', prompt='Pilih plat atau Cancel untuk batalkan')
            if not plate:
                self.append_log('Manual entry cancelled')
                return
        try:
            r = manual_event(plate, event='entry', image_path='manual')
            self.append_log(f"Manual ENTRY: {r.get('plate_id', plate)} at {r.get('timestamp','')}")
        except Exception as e:
            self.append_log('Manual entry error: ' + str(e))

    def _manual_keluar(self):
        plate = self.last_detected_plate
        if not plate:
            # let user pick from recent plates instead of typing
            plate = self.select_plate_dialog(title='Pilih plat untuk keluar', prompt='Pilih plat untuk keluar atau Cancel untuk batalkan')
            if not plate:
                self.append_log('Manual exit cancelled')
                return
        # ask for optional remark/keterangan
        remark = simpledialog.askstring('Keterangan keluar', 'Masukkan keterangan keluar (opsional):', parent=self.root)
        try:
            r = manual_event(plate, event='exit', image_path='manual', remark=remark or '')
            self.append_log(f"Manual EXIT: {r.get('plate_id', plate)} at {r.get('timestamp','')} duration={r.get('duration_s','')}")
        except Exception as e:
            self.append_log('Manual exit error: ' + str(e))


if __name__ == '__main__':
    root = tk.Tk()
    app = ParkingUI(root)
    root.mainloop()
