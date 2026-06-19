Sistem Parkir Cerdas Sederhana (prototype)

Ringkasan
- Membaca gambar simulasi CCTV dari folder `image/`.
- Mendeteksi area plat nomor dengan metode contour heuristik.
- Koreksi perspektif plat agar tegak.
- Tingkatkan kontras menggunakan gamma correction.
- Simpan hasil crop ke `output/plates/` dengan timestamp.
- Catat log event (entry/exit) di `output/parking_log.csv`.

Cara pakai
1. Siapkan folder gambar: letakkan file JPG/PNG di folder `image/` (di folder script).
2. Pasang dependensi:

```powershell
pip install -r requirements.txt
```

3. Jalankan:

```powershell
python run_parking_system.py --input image --output output --gamma 1.5
```

Catatan teknis
- Deteksi plat menggunakan heuristik (edge + contour). Untuk produksi sebaiknya ganti dengan detector khusus atau OCR untuk membaca nomor.
- ID plat dibuat dari hash sederhana citra crop; ini hanya untuk keperluan demo.
- Estimasi waktu parkir sederhana: jika plate muncul lagi setelah entry, dianggap exit dan lama parkir dihitung.

File penting
- `plate_utils.py` : fungsi deteksi, koreksi perspektif, gamma, simpan.
- `run_parking_system.py` : runner yang memproses folder gambar dan membuat log.
- `output/` : hasil crop dan `parking_log.csv`.

Lisensi: contoh untuk keperluan praktikum.