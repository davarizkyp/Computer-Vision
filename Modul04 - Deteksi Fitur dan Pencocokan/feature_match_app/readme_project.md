# FeatureMatch Vision App - Penjelasan Proyek

## 1. Gambaran Umum
Project `feature_match_app` adalah aplikasi sederhana untuk membandingkan dan mencocokkan fitur visual di gambar. Proyek ini dibuat sebagai tugas Modul 4 tentang Deteksi Fitur dan Pencocokan.

Aplikasi ini terdiri dari 4 fase utama:
- Fase 1: Benchmark berbagai detektor fitur
- Fase 2: Robust matching antara dua gambar
- Fase 3: Object recognition dari template ke scene
- Fase 4: Image retrieval (pencarian gambar berdasarkan query)

Proyek ini menggunakan OpenCV untuk deteksi fitur, pencocokan, dan visualisasi, serta Matplotlib untuk membuat grafik dan tampilan hasil.

## 2. Struktur Folder Utama

```
feature_match_app/
  main.py
  detector_benchmark.py
  robust_matcher.py
  object_recognizer.py
  image_retriever.py
  utils/
    io_utils.py
    visualization.py
  data/
    templates/      # template objek untuk fase 3 (contoh sudah tersedia)
    database/       # gambar database untuk fase 4
    query/          # contoh gambar query (opsional)
  results/          # output visualisasi dan file hasil
  requirements.txt
  readme_project.md
```

## 3. Library yang Digunakan

- `opencv-contrib-python`: OpenCV dengan modul tambahan seperti SIFT, AKAZE, BRISK.
- `numpy`: Operasi numerik dan array.
- `matplotlib`: Menampilkan dan menyimpan grafik/visualisasi.

## 4. Penjelasan Fungsi dan File Penting

### `main.py`
File utama yang menjalankan keempat fase. Jika tidak ada parameter, maka semua fase dijalankan secara berurutan.
- `run_fase1()`: benchmark detektor
- `run_fase2()`: robust matcher
- `run_fase3()`: object recognition
- `run_fase4()`: image retrieval
- `CONFIG`: tempat pengaturan parameter.

### `detector_benchmark.py`
Membandingkan detektor fitur sebagai berikut:
- Harris
- Shi-Tomasi
- SIFT
- ORB
- AKAZE
- FAST
- BRISK

Proses:
1. Deteksi titik penting (keypoints)
2. Hitung waktu eksekusi
3. Tampilkan jumlah keypoint dan grafik perbandingan

### `robust_matcher.py`
Melakukan pencocokan fitur antara dua gambar menggunakan:
- Detektor: SIFT, ORB, AKAZE, BRISK
- Matcher: FLANN atau BFMatcher
- Ratio test (Lowe's ratio)
- Verifikasi geometri dengan RANSAC

Output: gambar hasil matching dan informasi jumlah inlier.

### `object_recognizer.py`
Mendeteksi template objek di dalam gambar scene.
Proses:
1. Tambahkan template gambar (folder `data/templates/` atau sintetis jika kosong)
2. Ekstrak fitur SIFT setiap template
3. Bandingkan setiap template dengan scene menggunakan FLANN + ratio test
4. Verifikasi dengan RANSAC
5. Gambar hasil deteksi sebagai poligon di scene

### `image_retriever.py`
Sistem pencarian gambar berdasarkan query.
Langkah:
1. Bangun index fitur dari folder `data/database/`
2. Ekstrak fitur query
3. Hitung skor kesamaan berdasarkan jumlah match
4. Urutkan hasil dan tampilkan top-K

### `utils/io_utils.py`
Fungsi kecil untuk:
- Memuat gambar dari file
- Memuat banyak gambar dari folder
- Menyimpan gambar
- Membuat direktori hasil jika belum ada

### `utils/visualization.py`
Fungsi bantu menampilkan gambar berdampingan dan plot bar chart.

## 5. Cara Kerja Proyek (Sederhana)

Secara ringkas, proyek bekerja sebagai berikut:
1. `main.py` dimulai.
2. `main.py` memilih fase berdasarkan argumen atau menjalankan semua fase.
3. Jika data tidak tersedia di folder, aplikasi membuat gambar sintetis otomatis.
4. Setiap fase melakukan ekstraksi fitur, pencocokan, atau pencarian, lalu menyimpan hasil visual di `results/`.

## 6. Cara Menjalankan

### Install dependensi
```bash
pip install -r requirements.txt
```

### Menjalankan semua fase sekaligus
```bash
python main.py
```

### Menjalankan fase tertentu saja
```bash
python main.py --fase 1
python main.py --fase 2
python main.py --fase 3
python main.py --fase 4
```

### Menjalankan dengan gambar sendiri
```bash
python main.py --fase 1 --img path/ke/gambar.jpg
python main.py --fase 2 --img path/ke/gambar1.jpg --img2 path/ke/gambar2.jpg
python main.py --fase 3 --img path/ke/scene.jpg
python main.py --fase 4 --img path/ke/query.jpg --db data/database
```

## 7. Menambah dan Mengganti Gambar

### Upload gambar baru
- Untuk **Fase 3 (Object Recognition)**: tambahkan file JPG/PNG ke folder `data/templates/`.
- Untuk **Fase 4 (Image Retrieval)**: tambahkan file JPG/PNG ke folder `data/database/`.
- Untuk **Fase 2 (Robust Matcher)**: Anda bisa upload dua gambar apa pun, lalu jalankan dengan `--img` dan `--img2`.
- Untuk **Fase 1 (Benchmark)**: upload satu gambar dan jalankan dengan `--img`.

> Catatan: Jika Anda memiliki file gambar dari lampiran ini, simpan file tersebut ke folder yang sesuai di atas. Setelah gambar berada di dalam folder, jalankan kembali `python main.py --fase 3` atau `python main.py --fase 4`.

### Apakah cukup upload saja?
- Ya, jika Anda memasukkan file gambar ke folder yang benar, program akan otomatis memuatnya di fase yang sesuai.
- Untuk Fase 3 dan Fase 4, jika folder sudah berisi gambar, program akan memakai gambar tersebut tanpa membuat data sintetis.

### Lokasi kode yang bisa diubah
- `main.py` baris sekitar **54**: default folder `templates_dir` untuk Fase 3.
- `main.py` baris sekitar **61**: default folder `database_dir` untuk Fase 4.
- `main.py` baris sekitar **148**: fungsi `run_fase3()` membaca semua gambar dari `data/templates/`.
- `main.py` baris sekitar **202**: fungsi `run_fase4()` membaca semua gambar dari `data/database/`.
- `main.py` baris sekitar **253-259**: argumen command line `--fase`, `--img`, `--img2`, dan `--db`.
- `main.py` baris sekitar **295**: `main()` memanggil fase yang dipilih.

### Contoh alur jika ingin ganti gambar
1. Upload file baru ke `data/templates/`.
2. Jalankan:
   ```bash
   python main.py --fase 3
   ```
3. Hasil deteksi disimpan di `results/recognition_result.png`.

### Contoh untuk image retrieval dengan query sendiri
1. Upload gambar ke `data/database/`.
2. Jalankan:
   ```bash
   python main.py --fase 4 --img path/ke/query.jpg
   ```

## 8. Output yang Dihasilkan

Hasil visual disimpan di folder `results/`:
- `benchmark_keypoints.png`: keypoint setiap detektor
- `benchmark_chart.png`: grafik perbandingan detektor
- `match_SIFT_FLANN.png`, `match_ORB_BF.png`, `match_AKAZE_FLANN.png`: hasil matching dua gambar
- `recognition_result.png`: hasil object recognition dengan kotak objek
- `retrieval_result.png`: hasil image retrieval top-K
- `retrieval_index.pkl`: index fitur database yang disimpan

## 8. Status dan Perbaikan

✅ Project sudah dapat dijalankan.
- Fase 1, 2, 3, dan 4 telah diuji pada lingkungan saat ini.
- Jika folder `data/templates/` atau `data/database/` tidak ada atau kosong, aplikasi akan membuat data sintetis otomatis untuk demo.

⚠️ Catatan kecil:
- Jika dijalankan di lingkungan tanpa tampilan GUI, Matplotlib dapat mengeluarkan peringatan `FigureCanvasAgg is non-interactive`.
- Peringatan ini tidak menghentikan program; hasil tetap disimpan di folder `results/`.
- Untuk melihat gambar hasil secara langsung, gunakan komputer dengan lingkungan desktop atau GUI aktif.

## 9. Tips untuk Orang Awam

- `main.py` adalah program utama. Ketik perintah `python main.py` untuk menjalankan semua bagian.
- `results/` adalah tempat semua gambar hasil kerja disimpan.
- `data/templates/` dan `data/database/` bisa diisi sendiri, tapi jika kosong, program akan menggunakan gambar buatan sendiri untuk demo.
- Untuk melihat contoh hasil, buka file gambar di folder `results/` setelah script selesai.
