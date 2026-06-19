# Praktikum Modul 04: Deteksi Fitur dan Pencocokan

## 📘 Overview
Modul 04 berfokus pada deteksi fitur lokal, pembuatan deskriptor, pencocokan fitur, dan verifikasi geometri. Praktikum ini mengajarkan alur lengkap dari deteksi corner hingga aplikasi real-world seperti deteksi objek berbasis fitur, image retrieval, dan augmented reality.

## 🎯 Tujuan Pembelajaran
- Memahami dasar deteksi fitur: corner, keypoint, dan edge.
- Memahami perbedaan antara detektor dan deskriptor fitur.
- Mempraktikkan teknik matching dengan BFMatcher, FLANN, dan ratio test.
- Menguasai verifikasi geometris menggunakan homography dan RANSAC.
- Menganalisis invariansi fitur terhadap rotasi, skala, dan iluminasi.
- Membangun aplikasi praktis: deteksi objek, image retrieval, dan AR marker.

## 📂 Struktur Folder Praktikum
- `01_harris_corner_detection.py` sampai `20_proyek_feature_matching_app.py`: 20 program praktikum utama.
- `image/`: kumpulan gambar input untuk setiap program.
- `output/`: direktori tempat hasil visualisasi dan output file disimpan.
- `download_image.py`: helper untuk mendownload dataset atau aset gambar jika diperlukan.

## 🔧 Cara Mengganti Gambar Input
- Semua input gambar berada di folder `image/`.
- Untuk program deteksi fitur dasar (`01_...`, `02_...`, `03_...`, `04_...`, `05_...`), kamu bisa memilih gambar langsung dengan argumen baris perintah:
  - `python 01_harris_corner_detection.py --image bangunan.jpg`
  - `python 02_shi_tomasi_corner.py --image bangunan.jpg`
  - `python 03_sift_feature_detection.py --image bangunan.jpg`
  - `python 04_orb_feature_detection.py --image bangunan.jpg`
  - `python 05_akaze_dan_fast.py --image bangunan.jpg`
- Untuk program akhir `20_proyek_feature_matching_app.py`, gunakan argumen `--scene`:
  - `python 20_proyek_feature_matching_app.py --scene scene_buku.jpg`
- Jika argumen tidak diberikan, program akan:
  - menggunakan default image yang sudah ditentukan di dalam skrip, atau
  - meminta kamu memilih file yang tersedia dari folder `image/`.
- Untuk melihat nama file yang tersedia, buka folder `image/` dan pakai nama file persis seperti yang ada di sana.

## 📌 Lokasi Kode Input Gambar per Program
Berikut daftar file dan baris kode yang langsung menangani input gambar atau daftar file input di setiap skrip.

- `01_harris_corner_detection.py`
  - line 48: `def muat_gambar(filename="scene_left.jpg")`
  - line 83: `def pilih_gambar(default=None)`
  - line 364: `img = muat_gambar(pilih_gambar(default="bangunan.jpg"))`
- `02_shi_tomasi_corner.py`
  - line 47: `def muat_gambar(filename="bangunan.jpg")`
  - line 81: `def pilih_gambar(default=None)`
  - line 343: `img = muat_gambar(pilih_gambar(default="bangunan.jpg"))`
- `03_sift_feature_detection.py`
  - line 53: `def muat_gambar(filename="bangunan.jpg")`
  - line 91: `def pilih_gambar(default=None)`
  - line 379: `img = muat_gambar(pilih_gambar(default="bangunan.jpg"))`
- `04_orb_feature_detection.py`
  - line 50: `def muat_gambar(filename="bangunan.jpg")`
  - line 90: `def pilih_gambar(default=None)`
  - line 390: `img = muat_gambar(pilih_gambar(default="bangunan.jpg"))`
- `05_akaze_dan_fast.py`
  - line 50: `def muat_gambar(filename="bangunan.jpg")`
  - line 98: `def pilih_gambar(default=None)`
  - line 457: `img = muat_gambar(pilih_gambar(default="bangunan.jpg"))`
- `06_brute_force_matching.py`
  - line 26: `def muat_gambar_pasangan()`
  - line 37: `img = cv2.imread(jalur)`
  - line 344: `gray1, gray2, img1_bgr, img2_bgr = muat_gambar_pasangan()`
- `07_flann_matching_ratio_test.py`
  - line 27: `def muat_gambar_pasangan()`
  - line 37: `img = cv2.imread(jalur)`
  - line 353: `gray1, gray2, img1_bgr, img2_bgr = muat_gambar_pasangan()`
- `08_homography_ransac.py`
  - line 26: `def muat_gambar_pasangan()`
  - line 36: `img = cv2.imread(jalur)`
  - line 378: `gray1, gray2, img1_bgr, img2_bgr = muat_gambar_pasangan()`
- `09_object_detection_feature.py`
  - line 214: `templates[nama] = cv2.imread(os.path.join(IMAGE_DIR, f"objek_{nama}.jpg"))`
  - line 217: `scenes[nama] = cv2.imread(os.path.join(IMAGE_DIR, f"scene_{nama}.jpg"))`
- `10_feature_invariance_rotasi.py`
  - line 26: `def muat_gambar_pasangan()`
  - line 34: `img = cv2.imread(jalur)`
  - line 285: `gray_ref, img_bgr = muat_gambar_pasangan()`
- `11_feature_invariance_skala.py`
  - line 26: `def muat_gambar_pasangan()`
  - line 34: `img = cv2.imread(jalur)`
  - line 294: `gray_ref, img_bgr = muat_gambar_pasangan()`
- `12_feature_invariance_iluminasi.py`
  - line 26: `def muat_gambar_pasangan()`
  - line 34: `img = cv2.imread(jalur)`
  - line 295: `gray_ref, img_bgr = muat_gambar_pasangan()`
- `13_deskriptor_perbandingan.py`
  - line 29: `def muat_gambar_pasangan()`
  - line 38: `img = cv2.imread(jalur)`
  - line 482: `gray1, gray2, img1_bgr, img2_bgr = muat_gambar_pasangan()`
- `14_geometric_verification_detail.py`
  - line 69: `img_left = cv2.imread(os.path.join(IMAGE_DIR, "scene_left.jpg"))`
  - line 72: `img_right = cv2.imread(os.path.join(IMAGE_DIR, "scene_right.jpg"))`
- `15_image_retrieval.py`
  - line 37: `daftar_file = glob.glob(os.path.join(IMAGE_DIR, "*.jpg"))`
  - line 99: `img = cv2.imread(filepath)`
- `16_ar_marker_detection.py`
  - line 70: `img_marker = cv2.imread(os.path.join(IMAGE_DIR, "ar_marker.jpg"))`
- `17_keypoint_repeatability.py`
  - line 70: `img_ref = cv2.imread(os.path.join(IMAGE_DIR, "bangunan.jpg"))`
- `18_multi_image_matching.py`
  - line 69: parser `-s/--set` untuk memilih set gambar
  - line 112: `img = cv2.imread(fpath)` untuk memuat setiap gambar di set
- `19_feature_matching_pipeline.py`
  - line 294: `templates[nama] = cv2.imread(os.path.join(IMAGE_DIR, f"objek_{nama}.jpg"))`
  - line 297: `scenes[nama] = cv2.imread(os.path.join(IMAGE_DIR, f"scene_{nama}.jpg"))`
- `20_proyek_feature_matching_app.py`
  - line 64: `def pilih_scene(default_scenes)`
  - line 171: `daftar_scene = pilih_scene(available_scene_candidates)`
  - line 179: `img_scene = cv2.imread(os.path.join(IMAGE_DIR, scene_file))`

## 📝 Cara Mengubah Gambar Input
- Jika kamu ingin mengganti default image di kode, buka skrip yang ingin dijalankan di:
  - `Modul04 - Deteksi Fitur dan Pencocokan/praktikum/`
- Cari fungsi berikut:
  - `def pilih_gambar(default="...")` untuk program yang memilih satu gambar input.
  - `def muat_gambar(filename="...")` untuk program deteksi fitur dasar.
  - `def muat_gambar_pasangan()` untuk program yang memuat sepasang gambar.
- Ubah nama default file di parameter `default=...` atau `filename="..."` agar program memuat gambar yang kamu inginkan.
- Contoh:
  - `query1_nama = pilih_gambar(default="scene_left.jpg")`
  - `img = muat_gambar(pilih_gambar(default="bangunan.jpg"))`
  - `img_marker = cv2.imread(os.path.join(IMAGE_DIR, marker_filename))`
- Untuk menjalankan tanpa mengubah kode, cukup pakai argumen CLI:
  - `python 05_akaze_dan_fast.py --image bangunan.jpg`
  - `python 15_image_retrieval.py --image scene_left.jpg`
  - `python 20_proyek_feature_matching_app.py --scene scene_buku.jpg`
- Untuk program yang meminta pilihan interaktif, jika tidak menggunakan argumen CLI, kamu dapat memasukkan nomor atau nama file saat diminta.

## 🧠 Detail Program Lengkap
Blok ini menjelaskan setiap program secara lengkap: apa tujuannya, bagaimana alur kerjanya, library mana yang dipakai, fungsi OpenCV penting yang harus diketahui, dan hasil apa yang boleh diharapkan.

### 01 - `01_harris_corner_detection.py`
Program ini mengajarkan bagaimana mendeteksi sudut (corner) di gambar menggunakan algoritma Harris. Sudut dipilih karena ia menunjukkan perubahan intensitas yang besar di dua arah, sehingga menjadi fitur penting untuk pelacakan dan pencocokan citra.
- Library utama:
  - `os`: untuk membaca file serta memeriksa dan membuat folder output.
  - `numpy`: untuk operasi matriks dan manipulasi piksel.
  - `cv2`: OpenCV untuk membaca gambar, mengubah ruang warna, menghitung gradien, dan mendeteksi corner.
  - `matplotlib.pyplot`: untuk menampilkan hasil visual dalam format plot.
- Fungsi penting:
  - `cv2.imread()`: membaca gambar dari disk.
  - `cv2.cvtColor()`: mengubah BGR ke grayscale agar gradien bisa dihitung.
  - `cv2.Sobel()`: menghitung gradien horizontal dan vertikal yang diperlukan untuk matriks struktur.
  - `cv2.cornerHarris()`: menghitung respons Harris pada setiap piksel.
  - `cv2.dilate()`: mempertegas hasil deteksi agar mudah divisualisasikan.
  - `cv2.goodFeaturesToTrack()`: memberikan perbandingan antara Harris dan metode lain.
  - `cv2.circle()`: menggambar titik-titik corner pada citra hasil.
- Alur kerja:
  1. Buka gambar dari `image/` dan konversi ke grayscale.
  2. Hitung gradien x dan y menggunakan `cv2.Sobel()`.
  3. Susun matriks M dari kombinasi gradien dan tentukan respons Harris.
  4. Terapkan threshold untuk menyaring corner yang lemah.
  5. Tampilkan dan simpan citra dengan corner yang ditandai.
- Hasil yang diharapkan: visualisasi sudut pada area tepi yang saling berpotongan, plus grafik/respons corner jika tersedia.

### 02 - `02_shi_tomasi_corner.py`
Program ini memperkenalkan metode Shi-Tomasi untuk deteksi sudut. Metode ini bekerja dengan memilih sudut berdasarkan nilai eigenvalue terkecil dari matriks struktur, yang biasanya lebih stabil daripada Harris.
- Library utama:
  - `os`, `numpy`, `cv2`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.goodFeaturesToTrack()`: mendeteksi corner terbaik.
  - `cv2.cornerSubPix()`: memperbaiki posisi corner ke akurasi sub-piksel.
  - `cv2.circle()`, `cv2.line()`, `cv2.polylines()`: menggambar titik dan area hasil.
- Alur kerja:
  1. Buka gambar dan ubah ke grayscale.
  2. Pilih corner terbaik dengan `goodFeaturesToTrack()`.
  3. Sesuaikan parameter `maxCorners`, `qualityLevel`, `minDistance` untuk melihat efek pada jumlah corner.
  4. Perbaiki posisi dengan `cornerSubPix()` agar hasil lebih presisi.
  5. Tampilkan hasil akhir.
- Hasil yang diharapkan: gambar dengan corner yang stabil dan terdistribusi baik pada objek penting.

### 03 - `03_sift_feature_detection.py`
Program ini menampilkan SIFT, metode deteksi fitur yang kuat terhadap perubahan rotasi dan skala. SIFT menghasilkan keypoint dan deskriptor yang dapat dicocokkan antar gambar.
- Library utama:
  - `os`, `numpy`, `cv2`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.SIFT_create()`: membuat objek SIFT.
  - `cv2.drawKeypoints()`: menggambar keypoint dengan skala dan orientasi.
  - `cv2.circle()`, `cv2.rectangle()`: menandai fitur dengan visual sederhana.
- Alur kerja:
  1. Buka gambar dan konversi ke grayscale.
  2. Buat SIFT dengan `cv2.SIFT_create()`.
  3. Jalankan `detectAndCompute()` untuk mendapatkan keypoint dan deskriptor.
  4. Visualisasikan keypoint pada citra.
  5. Tunjukkan bagaimana parameter `nfeatures` mengubah jumlah fitur.
- Hasil yang diharapkan: citra dengan keypoint SIFT yang digambarkan, serta pemahaman bahwa SIFT bekerja pada banyak skala.

### 04 - `04_orb_feature_detection.py`
Program ini menguji ORB, detektor fitur cepat yang memakai kombinasi FAST dan BRIEF. Ini berguna untuk aplikasi real-time karena lebih ringan daripada SIFT.
- Library utama:
  - `os`, `time`, `numpy`, `cv2`, `matplotlib.pyplot`, `matplotlib.patches`.
- Fungsi penting:
  - `cv2.ORB_create()`: membuat objek ORB.
  - `cv2.drawKeypoints()`: menampilkan hasil deteksi ORB.
  - `cv2.SIFT_create()`: sebagai pembanding fitur lebih mahal.
  - `cv2.circle()`, `cv2.ellipse()`: menandai fitur dan area pengujian.
- Alur kerja:
  1. Buka gambar dan buat objek ORB.
  2. Deteksi keypoint dan hitung deskriptor ORB.
  3. Visualisasikan keypoint ORB.
  4. Bandingkan output ORB dengan SIFT untuk menilai perbedaan distribusi fitur.
- Hasil yang diharapkan: citra dengan keypoint ORB yang cepat dideteksi dan pemahaman tentang tradeoff antara kecepatan dan jumlah fitur.

### 05 - `05_akaze_dan_fast.py`
Program ini membandingkan AKAZE dan FAST. AKAZE adalah detektor/deskriptor yang lebih tahan terhadap noise dan tekstur, sementara FAST hanya detektor cepat untuk corner.
- Library utama:
  - `os`, `time`, `numpy`, `cv2`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.AKAZE_create()`: membuat detektor-deskriptor AKAZE.
  - `cv2.FastFeatureDetector_create()`: membuat detektor FAST.
  - `cv2.drawKeypoints()`: visualisasi fitur.
  - `cv2.cornerHarris()`, `cv2.GaussianBlur()`: perbandingan klasik dan smoothing.
- Alur kerja:
  1. Buka gambar dan lakukan preprocess jika perlu.
  2. Jalankan deteksi AKAZE dan FAST.
  3. Bandingkan jumlah dan distribusi keypoint.
  4. Tampilkan hasil keseluruhan.
- Hasil yang diharapkan: analisis perbedaan antara fitur yang cepat (FAST) dan fitur yang lebih robust (AKAZE).

### 06 - `06_brute_force_matching.py`
Program ini menunjukkan cara mencocokkan fitur antara dua gambar menggunakan Brute-Force Matcher. Ini adalah teknik dasar sebelum mempelajari matcher yang lebih canggih.
- Library utama:
  - `os`, `cv2`, `numpy`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.ORB_create()`: deteksi dan deskripsi fitur.
  - `cv2.BFMatcher()`: mencocokkan semua pasangan deskriptor.
  - `cv2.drawMatches()`, `cv2.drawMatchesKnn()`: visualisasi match.
  - `cv2.warpAffine()`: memperlihatkan transformasi citra.
- Alur kerja:
  1. Buka dua gambar dan deteksi fitur ORB.
  2. Cocokkan deskriptor dengan `BFMatcher`.
  3. Terapkan `knnMatch()` dan filter dengan ratio test.
  4. Bandingkan `crossCheck` dengan ratio test.
  5. Tampilkan gambar hasil matching.
- Hasil yang diharapkan: visual match antar gambar, plus pemahaman bahwa filtering diperlukan untuk menghapus match buruk.

### 07 - `07_flann_matching_ratio_test.py`
Program ini memperkenalkan FLANN, matcher yang lebih cepat untuk dataset besar, dan menjelaskan penggunaan ratio test untuk mendapatkan match yang lebih handal.
- Library utama:
  - `os`, `time`, `cv2`, `numpy`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.SIFT_create()`, `cv2.ORB_create()`: ekstraksi fitur.
  - `cv2.FlannBasedMatcher()`: matcher cepat berbasis indeks.
  - `cv2.findHomography()`: verifikasi geometri tambahan.
  - `cv2.drawMatchesKnn()`: visualisasi match dari KNN.
- Alur kerja:
  1. Buka gambar dan ekstrak fitur.
  2. Konfigurasikan FLANN untuk SIFT atau ORB.
  3. Jalankan `knnMatch()` dan filter dengan ratio test.
  4. Bandingkan hasil FLANN dengan BFMatcher.
  5. Tampilkan match terbaik dan statistik.
- Hasil yang diharapkan: pemahaman bahwa FLANN cocok untuk matching cepat dan bahwa ratio test membantu memperbaiki kualitas match.

### 08 - `08_homography_ransac.py`
Program ini menjelaskan bagaimana mencocokkan dua gambar lewat transformasi perspektif Homography, dengan RANSAC untuk menyingkirkan match palsu.
- Library utama:
  - `os`, `cv2`, `numpy`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.findHomography(..., cv2.RANSAC)`: estimasi homography dengan robust terhadap outlier.
  - `cv2.warpPerspective()`: menerapkan transformasi perspektif.
  - `cv2.addWeighted()`: mengoverlay hasil warp.
  - `cv2.circle()`, `cv2.line()`: menandai match dan area penting.
- Alur kerja:
  1. Buka dua gambar dengan overlap.
  2. Ekstrak fitur SIFT dan cocokkan.
  3. Hitung homography dengan RANSAC.
  4. Tampilkan inlier dan hasil warp.
  5. Pelajari pengaruh threshold RANSAC.
- Hasil yang diharapkan: overlay citra yang konsisten perspektif dan inlier match yang jelas.

### 09 - `09_object_detection_feature.py`
Program ini mempraktikkan deteksi objek planar dalam sebuah scene dengan mencocokkan fitur antara template objek dan scene.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`.
- Fungsi penting:
  - `cv2.SIFT_create()`: ekstraksi fitur template dan scene.
  - `cv2.FlannBasedMatcher()`: pencocokan fitur.
  - `cv2.findHomography()`: memverifikasi posisi objek.
  - `cv2.perspectiveTransform()`: memetakan koordinat template ke scene.
  - `cv2.putText()`, `cv2.polylines()`: anotasi hasil deteksi.
- Alur kerja:
  1. Muat template objek dan scene target.
  2. Ekstrak fitur dan cocokkan menggunakan FLANN.
  3. Filter match dengan ratio test.
  4. Estimasi posisi objek dengan homography.
  5. Tandai objek pada scene dengan bounding box.
- Hasil yang diharapkan: deteksi objek planar berupa kotak terlabel dan laporan confidence.

### 10 - `10_feature_invariance_rotasi.py`
Program ini menguji kekuatan detektor terhadap rotasi. Ini penting karena dalam banyak aplikasi, objek dapat muncul dalam orientasi berbeda.
- Library utama:
  - `os`, `cv2`, `numpy`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.getRotationMatrix2D()`, `cv2.warpAffine()`: memutar citra.
  - `cv2.SIFT_create()`, `cv2.ORB_create()`, `cv2.AKAZE_create()`: deteksi fitur.
  - `cv2.BFMatcher()`, `cv2.FlannBasedMatcher()`: matching antar versi rotasi.
- Alur kerja:
  1. Buat beberapa versi rotasi dari gambar asli.
  2. Deteksi dan ekstrak fitur dari setiap versi.
  3. Cocokkan fitur dengan gambar asli.
  4. Hitung berapa banyak match yang masih valid.
  5. Plot hasil untuk setiap sudut rotasi.
- Hasil yang diharapkan: grafik yang menunjukkan perbedaan ketahanan fitur terhadap rotasi.

### 11 - `11_feature_invariance_skala.py`
Program ini menunjukkan bagaimana fitur bertahan saat gambar diubah skalanya. Objek dalam dunia nyata sering dilihat dari jarak berbeda.
- Library utama:
  - `os`, `cv2`, `numpy`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.resize()`: membuat versi berskala.
  - `cv2.SIFT_create()`, `cv2.ORB_create()`, `cv2.AKAZE_create()`: mendeteksi fitur dari setiap skala.
  - `cv2.BFMatcher()`, `cv2.FlannBasedMatcher()`: matching antar citra.
- Alur kerja:
  1. Buka gambar asli dan buat versi yang lebih kecil/lebih besar.
  2. Deteksi fitur pada setiap versi.
  3. Cocokkan hasil dengan gambar asli.
  4. Analisis berapa banyak fitur yang tetap bertahan.
  5. Bandingkan hasil antar detektor.
- Hasil yang diharapkan: grafik match versus skala dan contoh fitur stabil.

### 12 - `12_feature_invariance_iluminasi.py`
Program ini mengevaluasi ketahanan fitur terhadap perubahan pencahayaan. Dengan menambah atau mengurangi brightness serta noise, kamu bisa melihat fitur mana yang tetap optimal.
- Library utama:
  - `os`, `cv2`, `numpy`, `matplotlib.pyplot`.
- Fungsi penting:
  - `cv2.GaussianBlur()`: menambahkan blur.
  - `cv2.add()`, `cv2.convertScaleAbs()`: mengubah brightness dan kontras.
  - `cv2.SIFT_create()`: mendeteksi fitur dalam kondisi berbeda.
  - `cv2.BFMatcher()`, `cv2.FlannBasedMatcher()`: mencocokkan fitur.
- Alur kerja:
  1. Buat beberapa versi gambar dengan pencahayaan berbeda.
  2. Deteksi fitur SIFT di setiap versi.
  3. Cocokkan kembali ke gambar asli.
  4. Tampilkan heatmap atau grafik ketahanan fitur.
  5. Analisis mana kondisi yang paling merusak matching.
- Hasil yang diharapkan: insight bahwa SIFT lebih stabil terhadap iluminasi daripada detektor sederhana.

### 13 - `13_deskriptor_perbandingan.py`
Program ini membandingkan deskriptor seperti SIFT, ORB, AKAZE, dan BRISK. Fokusnya pada perbedaan tipe data, ukuran, kecepatan, dan kualitas match.
- Library utama:
  - `os`, `time`, `cv2`, `numpy`, `matplotlib.pyplot`, `matplotlib.patches`.
- Fungsi penting:
  - `cv2.SIFT_create()`, `cv2.ORB_create()`, `cv2.AKAZE_create()`, `cv2.BRISK_create()`: membuat setiap deskriptor.
  - `cv2.BFMatcher()`, `cv2.FlannBasedMatcher()`: mencocokkan fitur.
  - `cv2.findHomography()`: verifikasi geometri match.
  - `cv2.warpAffine()`: mengevaluasi ketahanan terhadap transformasi.
- Alur kerja:
  1. Ekstrak fitur dari pasangan gambar menggunakan semua metode.
  2. Catat dimensi, tipe data, dan waktu ekstraksi.
  3. Cocokkan deskriptor dan hitung kualitas match.
  4. Visualisasikan perbandingan dalam plot.
  5. Tarik kesimpulan kapan memakai deskriptor tertentu.
- Hasil yang diharapkan: tabel perbandingan dan insight bahwa SIFT float lebih akurat, sedangkan ORB/AKAZE/BRISK lebih cepat.

### 14 - `14_geometric_verification_detail.py`
Program ini adalah studi mendalam pada verifikasi geometri. Tujuannya memahami bagaimana match yang baik diuji secara geometris melalui homography dan epipolar geometry.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`, `random`.
- Fungsi penting:
  - `cv2.findHomography()`: menghitung homography dengan RANSAC.
  - `cv2.findFundamentalMat()`: menentukan fundamental matrix antara dua citra.
  - `cv2.computeCorrespondEpilines()`: menggambar garis epipolar.
  - `cv2.perspectiveTransform()`: mentransformasikan titik.
  - `cv2.drawMatches()`: visualisasi match yang valid.
- Alur kerja:
  1. Muat dua gambar dari sudut pandang berbeda.
  2. Deteksi fitur SIFT dan cocokkan.
  3. Verifikasi match dengan RANSAC.
  4. Hitung dan tampilkan garis epipolar.
  5. Bandingkan homography dengan fundamental matrix.
- Hasil yang diharapkan: pemahaman bahwa verifikasi geometris penting untuk membedakan match benar dari kecocokan kebetulan.

### 15 - `15_image_retrieval.py`
Program ini memperkenalkan konsep image retrieval: mencari gambar paling mirip dari sebuah koleksi menggunakan fitur lokal.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`, `glob`.
- Fungsi penting:
  - `cv2.ORB_create()`: ekstraksi fitur untuk semua gambar.
  - `cv2.BFMatcher()`: perhitungan skor kemiripan antar gambar.
  - `cv2.cvtColor()`: menyiapkan citra untuk pemrosesan.
  - `cv2.imread()`: membaca dataset.
- Alur kerja:
  1. Muat semua gambar dalam folder `image/`.
  2. Ekstrak fitur ORB untuk setiap gambar database.
  3. Ambil query image dan cocokkan dengan database.
  4. Hitung skor kemiripan berdasarkan jumlah good matches.
  5. Tampilkan daftar image teratas.
- Hasil yang diharapkan: top-5 gambar paling mirip serta pemahaman dasar content-based image retrieval.

### 16 - `16_ar_marker_detection.py`
Program ini membangun aplikasi AR sederhana menggunakan marker planar. Marker dikenali lewat feature matching, kemudian grafik atau overlay ditempatkan pada posisi marker.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`.
- Fungsi penting:
  - `cv2.ORB_create()`: deteksi fitur marker dan scene.
  - `cv2.BFMatcher()`: mencocokkan fitur.
  - `cv2.findHomography()`: menghitung transformasi marker ke scene.
  - `cv2.perspectiveTransform()`, `cv2.warpPerspective()`: memetakan overlay.
  - `cv2.addWeighted()`: mencampur overlay dengan scene.
  - `cv2.polylines()`, `cv2.putText()`: anotasi hasil.
- Alur kerja:
  1. Muat gambar marker dan scene.
  2. Ekstrak fitur ORB pada keduanya.
  3. Cocokkan fitur dan temukan lokasi marker.
  4. Hitung homography dan tempatkan overlay.
  5. Tampilkan hasil augmented reality.
- Hasil yang diharapkan: overlay virtual yang terpasang pada marker dengan sudut perspektif yang benar.

### 17 - `17_keypoint_repeatability.py`
Program ini menganalisis seberapa repeatable keypoint ketika gambar mengalami transformasi umum: rotasi, skala, blur, noise, dan perubahan brightness.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`.
- Fungsi penting:
  - `cv2.FastFeatureDetector_create()`, `cv2.SIFT_create()`, `cv2.ORB_create()`, `cv2.AKAZE_create()`: berbagai detektor.
  - `cv2.GaussianBlur()`: blur image.
  - `cv2.getRotationMatrix2D()`, `cv2.warpAffine()`: rotasi gambar.
  - `cv2.resize()`: scaling.
  - `cv2.BFMatcher()`: mencocokkan fitur ke citra asli.
- Alur kerja:
  1. Buka gambar original.
  2. Buat beberapa versi transformasi.
  3. Ekstrak fitur dari masing-masing versi.
  4. Cocokkan fitur kembali ke versi asli.
  5. Hitung persentase repeatability dan tampilkan grafik.
- Hasil yang diharapkan: nilai repeatability untuk berbagai detektor dan kondisi transformasi.

### 18 - `18_multi_image_matching.py`
Program ini mencocokkan fitur antar banyak gambar, sehingga dapat membentuk matriks similarity dan mengelompokkan gambar yang serupa.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `matplotlib.patches`, `itertools`.
- Fungsi penting:
  - `cv2.ORB_create()`: ekstraksi fitur untuk seluruh koleksi.
  - `cv2.BFMatcher()`: menghitung jumlah match antar pasangan gambar.
  - `cv2.rectangle()`, `cv2.polylines()`, `cv2.circle()`: visualisasi klaster.
  - `cv2.resize()`: membuat thumbnail output.
- Alur kerja:
  1. Baca semua gambar dalam folder.
  2. Ekstrak fitur ORB untuk setiap citra.
  3. Cocokkan setiap pasangan dan hitung skor similarity.
  4. Bentuk matriks similarity dan klaster gambar serupa.
  5. Visualisasikan hasil dalam graf dan heatmap.
- Hasil yang diharapkan: pemahaman tentang matching kolektif dan klaster gambar berdasarkan fitur.

### 19 - `19_feature_matching_pipeline.py`
Program ini adalah latihan membangun pipeline feature matching lengkap, dari deteksi fitur, deskripsi, matching, hingga evaluasi performa.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`.
- Fungsi penting:
  - `cv2.SIFT_create()`, `cv2.ORB_create()`, `cv2.AKAZE_create()`: memeriksa beberapa pipeline.
  - `cv2.FlannBasedMatcher()`, `cv2.BFMatcher()`: membandingkan matcher.
  - `cv2.findHomography()`: verifikasi geometri.
  - `cv2.drawMatches()`: visualisasi hasil matching.
- Alur kerja:
  1. Pilih beberapa kombinasi pipeline.
  2. Ekstrak fitur, cocokkan, dan verifikasi untuk setiap kombinasi.
  3. Kumpulkan metrik seperti jumlah match, inlier ratio, waktu, precision, recall.
  4. Bandingkan hasil tiap pipeline.
  5. Tampilkan visualisasi match dan ringkasan evaluasi.
- Hasil yang diharapkan: tabel performa pipeline dan wawasan tentang tradeoff akurasi versus kecepatan.

### 20 - `20_proyek_feature_matching_app.py`
Program ini menjadi proyek akhir yang menggabungkan semua teknik: deteksi fitur, matching, verifikasi homography, dan deteksi multi-objek di satu scene.
- Library utama:
  - `cv2`, `numpy`, `os`, `matplotlib.pyplot`, `time`.
- Fungsi penting:
  - `cv2.SIFT_create()`, `cv2.ORB_create()`, `cv2.AKAZE_create()`: memilih detektor yang paling sesuai.
  - `cv2.BFMatcher()`, `cv2.FlannBasedMatcher()`: matching object ke scene.
  - `cv2.findHomography()`: memvalidasi deteksi objek.
  - `cv2.perspectiveTransform()`: memetakan koordinat objek ke scene.
  - `cv2.polylines()`, `cv2.putText()`, `cv2.getTextSize()`: menggambar dan melabeli hasil deteksi.
- Alur kerja:
  1. Muat gambar objek yang akan dideteksi dan scene target.
  2. Ekstrak fitur dari setiap objek dan scene.
  3. Cocokkan fitur object ke scene.
  4. Verifikasi dengan homography dan tentukan objek terdeteksi.
  5. Gambar bounding box dan label di sekitar objek.
- Hasil yang diharapkan: aplikasi sederhana yang mendeteksi beberapa objek sekaligus dan menampilkan hasil dengan confidence.

## 🚀 Cara Menjalankan Praktikum
1. Buka terminal di folder:
   `Modul04 - Deteksi Fitur dan Pencocokan/praktikum`
2. Aktifkan virtual environment Python jika tersedia.
3. Pastikan paket terpasang:
   ```powershell
   pip install -r ..\..\requirements.txt
   ```
4. Jalankan program yang diinginkan:
   ```powershell
   python 01_harris_corner_detection.py
   ```
5. Buka folder `output/` untuk melihat hasil visualisasi dan file yang dihasilkan.

## 🔧 Dependensi Utama
- `Python 3.8+`
- `numpy`
- `opencv-python`
- `opencv-contrib-python` (untuk SIFT, AKAZE, dan beberapa fitur lanjutan)
- `matplotlib`

> Tip: jika versi OpenCV tidak mendukung SIFT, instal `opencv-contrib-python`.

## 📌 Catatan Penting
- Program `03_sift_feature_detection.py`, `09_object_detection_feature.py`, `13_deskriptor_perbandingan.py`, `14_geometric_verification_detail.py`, `17_keypoint_repeatability.py`, `19_feature_matching_pipeline.py`, dan `20_proyek_feature_matching_app.py` biasanya memerlukan fitur OpenCV Contrib.
- Jika suatu file input tidak ditemukan, beberapa skrip menyediakan fallback image sintetis.
- Output hasil disimpan otomatis ke folder `output/`.

## 💡 Saran Penggunaan
- Kerjakan program secara berurutan untuk memahami perkembangan konsep dari deteksi corner ke verifikasi geometri.
- Bandingkan hasil SIFT, ORB, dan AKAZE pada dataset yang sama untuk melihat perbedaan karakteristik.
- Gunakan hasil `18_multi_image_matching.py` dan `19_feature_matching_pipeline.py` untuk memahami aplikasi praktis dalam sistem retrieval dan pipeline.
- Untuk project akhir, cek format gambar di `image/` dan pastikan aset marker atau objek tersedia.

## 📚 Referensi Materi
- Deteksi fitur: Harris, Shi-Tomasi, FAST
- Deskriptor: SIFT, ORB, AKAZE, BRISK
- Matching: BFMatcher, FLANN, ratio test
- Verifikasi: RANSAC, homography, fundamental matrix
- Aplikasi: object detection, image retrieval, augmented reality

## ✅ Struktur Praktikum
```
Modul04 - Deteksi Fitur dan Pencocokan/
  praktikum/
    README.md
    01_harris_corner_detection.py
    02_shi_tomasi_corner.py
    ...
    20_proyek_feature_matching_app.py
    download_image.py
    image/
    output/
```

## 📌 Tips Debug
- Jika `cv2.SIFT_create()` error, pastikan `opencv-contrib-python` terinstall.
- Jika visualisasi tidak muncul, cek backend Matplotlib atau gunakan `plt.savefig()`.
- Jika output kosong, periksa apakah folder `image/` berisi file yang benar.
