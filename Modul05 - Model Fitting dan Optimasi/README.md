# Modul 05 - Model Fitting dan Optimasi

## Ringkasan Modul
Modul 05 membahas teknik model fitting dan optimasi penting di computer vision. Modul ini memakai data sintetis, data citra, dan contoh nyata untuk menunjukkan bagaimana model matematika dibangun, dievaluasi, dan diterapkan pada masalah visual.

Tujuan utama:
- Memahami perbedaan OLS, WLS, TLS, dan metode robust seperti RANSAC.
- Menggunakan homography dan transformasi perspektif untuk koreksi citra.
- Menganalisis regularisasi, cross-validation, dan denoising sebagai bentuk optimasi.
- Menggabungkan beberapa teknik menjadi pipeline end-to-end.

Library utama yang digunakan:
- `numpy` untuk operasi matriks dan numerik.
- `opencv-python` (`cv2`) untuk operasi citra, deteksi tepi, fitting shape, dan transformasi.
- `matplotlib` untuk visualisasi grafik dan hasil.
- `sklearn.cluster.KMeans` pada `15_kmeans_clustering.py` untuk clustering warna.

Format umum:
- Data input berada di folder `praktikum/image/`.
- Hasil visual disimpan di folder `praktikum/output/`.
- Jalankan setiap program dengan Python (misalnya `python 01_ordinary_least_squares.py`).

## Cara Menjalankan Program dengan Input Gambar Custom

### Opsi 1: Dengan CLI (Command-Line Interface)
Beberapa program mendukung pilihan gambar melalui CLI:

```bash
# Contoh: menjalankan 06_hough_transform_garis.py dengan gambar custom
python 06_hough_transform_garis.py --input "image/jalan.png"

# Contoh: menjalankan 13_template_matching.py dengan target dan template custom
python 13_template_matching.py --target "image/lena.jpg" --template "image/koin.png"

# Mengatur folder output custom
python 06_hough_transform_garis.py --input "image/jalan.png" --output_dir "output_custom/"
```

### Opsi 2: Pemilihan Interaktif (Jika Tidak Memberikan --input)
Jika Anda menjalankan program tanpa opsi `--input`, program akan menampilkan menu:

```bash
python 06_hough_transform_garis.py
```

Output di terminal:
```
Pilih file input dari folder:
  1. jalan.png
  2. koin.png
  3. lena.jpg
  4. papan_catur.jpg
Masukkan nomor file, atau tekan Enter untuk default [1]: 2
```

Ketik nomor file yang ingin digunakan, atau tekan Enter untuk memilih default.

### Daftar Program dengan Dukungan CLI Input

Program yang mendukung `--input` atau `--image`:
- `01_ordinary_least_squares.py` (opsi: `--image`)
- `06_hough_transform_garis.py` (opsi: `--input`)
- `07_hough_transform_lingkaran.py` (opsi: `--input`)
- `08_homography_estimation.py` (opsi: `--input`)
- `09_koreksi_perspektif_dokumen.py` (opsi: `--input`)
- `12_fitting_ellips_kontur.py` (opsi: `--input`)
- `13_template_matching.py` (opsi: `--target`, `--template`)
- `14_graph_cut_segmentation.py` (opsi: `--input`)
- `15_kmeans_clustering.py` (opsi: `--input`)
- `19_denoising_optimasi.py` (opsi: `--input`)
- `20_pipeline_gabungan.py` (opsi: `--input`)

Program dengan data sintetis (tidak perlu input gambar eksternal):
- `02_weighted_least_squares.py`
- `03_total_least_squares.py`
- `04_ransac_fitting_garis.py`
- `05_ransac_fitting_lingkaran.py`
- `10_irls_robust_fitting.py`
- `11_regularisasi_ridge_lasso.py`
- `16_kalman_filter_dasar.py`
- `17_convex_hull_shape_fitting.py`
- `18_cross_validation_model_selection.py`

---

## 01_ordinary_least_squares.py
Tujuan:
- Menjelaskan konsep Ordinary Least Squares (OLS) sebagai metode dasar fitting.
- Memperlihatkan perbedaan antara solusi manual, `np.linalg.lstsq`, dan `np.polyfit`.
- Menunjukkan `cv2.fitLine()` untuk fitting garis pada titik citra.

Untuk apa:
- Belajar cara menemukan garis/polynomial terbaik dari data yang berisik.
- Mengukur kualitas model dengan metrik `R²` dan `MSE`.

Fungsi utama:
- `np.linalg.inv`, `np.linalg.lstsq`, `np.polyfit`, `np.polyval`
- `cv2.fitLine` untuk fitting garis pada titik 2D.
- `matplotlib.pyplot` untuk memvisualisasikan data dan model.

Alur program:
1. Membuat data sintetis linear dengan noise.
2. Menghitung parameter lewat normal equation, `lstsq`, dan `polyfit`.
3. Membandingkan hasil dan menghitung `R²`.
4. Membuat data kuadratik dan fitting polinomial derajat 1, 2, 3.
5. Mengambil citra `lena.jpg`, mendeteksi titik gelap, lalu memfit garis menggunakan `cv2.fitLine()`.

Output:
- Grafik perbandingan OLS dan polynomial fitting.
- Hasil fitting garis pada citra dan laporan parameter model.

---

## 02_weighted_least_squares.py
Tujuan:
- Memperkenalkan Weighted Least Squares (WLS) untuk data dengan kualitas berbeda.
- Menunjukkan mengapa OLS kurang baik ketika noise tidak merata.

Untuk apa:
- Memperbaiki hasil fitting dengan memberi bobot lebih besar pada observasi yang lebih dapat dipercaya.

Fungsi utama:
- `np.linalg.lstsq`, `np.diag`, `np.linalg.inv`
- `matplotlib.pyplot` untuk visualisasi perbandingan.

Alur program:
1. Membuat data sintetis linear dengan noise heteroskedastik (noise meningkat seiring x).
2. Menghitung fitting OLS tanpa bobot dan WLS dengan bobot `1/variance`.
3. Membandingkan RMSE terhadap model ground truth.
4. Visualisasi data, kurva OLS dan WLS, serta residual.

Output:
- Plot perbandingan garis OLS vs WLS.
- Grafik residual untuk menunjukkan WLS lebih baik pada data heteroskedastik.

---

## 03_total_least_squares.py
Tujuan:
- Menjelaskan Total Least Squares (TLS) yang meminimalkan jarak orthogonal ke garis.
- Menunjukkan bahwa TLS lebih tepat bila kedua variabel mengandung noise.

Untuk apa:
- Fitting garis yang lebih robust ketika `x` dan `y` sama-sama berisik.

Fungsi utama:
- `np.linalg.svd`, `np.linalg.lstsq`, `cv2.fitLine`

Alur program:
1. Membuat data sintetis dengan noise pada `x` dan `y`.
2. Melakukan fitting OLS sebagai baseline.
3. Menggunakan SVD untuk menghitung TLS.
4. Membandingkan dengan hasil `cv2.fitLine()`.
5. Menghitung jarak orthogonal tiap titik ke garis dan membandingkan OLS/TLS.

Output:
- Angka error jarak orthogonal dan plot perbandingan.
- Visualisasi bahwa TLS menghasilkan garis yang lebih sesuai untuk data noisy dua arah.

---

## 04_ransac_fitting_garis.py
Tujuan:
- Menjelaskan algoritma RANSAC untuk fitting garis robust terhadap outlier.

Untuk apa:
- Fitting garis ketika data mengandung banyak outlier.

Fungsi utama:
- `np.random.choice`, `np.linalg.lstsq`, `cv2.fitLine`

Alur program:
1. Membuat data garis dengan 100 inlier dan 40 outlier.
2. Menerapkan OLS dan menunjukkan bagaimana OLS terpengaruh outlier.
3. Mengimplementasikan RANSAC manual: pilih 2 titik acak, buat garis, hitung inlier.
4. Refit garis dengan inlier terbaik.
5. Menghitung precision, recall, dan jumlah inlier.

Output:
- Model garis hasil RANSAC dan nilai inlier.
- Evaluasi seberapa baik RANSAC membedakan inlier dari outlier.

---

## 05_ransac_fitting_lingkaran.py
Tujuan:
- Memperkenalkan RANSAC untuk fitting lingkaran, bukan hanya garis.

Untuk apa:
- Mendeteksi lingkaran dalam data dengan outlier.

Fungsi utama:
- `np.linalg.solve`, `cv2.circle`, `np.sqrt`

Alur program:
1. Membuat titik inlier di sekitar lingkaran benar dan menambahkan outlier acak.
2. Mengimplementasikan fungsi fitting lingkaran dari 3 titik.
3. Menjalankan RANSAC untuk memilih lingkaran dengan inlier terbanyak.
4. Mengukur error center dan radius.

Output:
- Estimasi center dan radius lingkaran.
- Visualisasi dan laporan jumlah inlier.

---

## 06_hough_transform_garis.py
Tujuan:
- Menjelaskan Standard dan Probabilistic Hough Transform untuk deteksi garis.

Untuk apa:
- Mendeteksi garis pada gambar jalan atau struktur biner.

Fungsi utama:
- `cv2.Canny`, `cv2.HoughLines`, `cv2.HoughLinesP`, `cv2.line`

Alur program:
1. Memuat gambar `jalan.png`.
2. Mengubah ke grayscale, blur, lalu mendeteksi tepi dengan Canny.
3. Mendeteksi garis menggunakan `HoughLines` dan menggambar hasilnya.
4. Mendeteksi garis menggunakan `HoughLinesP` dengan endpoint.
5. Mengilustrasikan accumulator Hough secara manual.

Output:
- Gambar edge, hasil standard Hough, hasil probabilistic Hough, dan accumulator space.

---

## 07_hough_transform_lingkaran.py
Tujuan:
- Menjelaskan Hough Circle Transform untuk deteksi lingkaran.

Untuk apa:
- Mendeteksi objek bundar seperti koin.

Fungsi utama:
- `cv2.HoughCircles`, `cv2.GaussianBlur`, `cv2.circle`, `cv2.putText`

Alur program:
1. Memuat gambar koin.
2. Preprocessing dengan grayscale dan blur.
3. Mendeteksi lingkaran dengan `cv2.HoughCircles`.
4. Menguji pengaruh parameter `dp` dan `param2`.
5. Menilai deteksi pada gambar noisy dan sintetis banyak lingkaran.

Output:
- Gambar deteksi lingkaran, plot parameter, dan analisis sensitivitas parameter.

---

## 08_homography_estimation.py
Tujuan:
- Memahami homography, yaitu transformasi perspektif 3x3.

Untuk apa:
- Koreksi perspektif, transformasi bidang, dan augmented reality.

Fungsi utama:
- `cv2.getPerspectiveTransform`, `cv2.findHomography`, `cv2.warpPerspective`, `cv2.perspectiveTransform`, `cv2.decomposeHomographyMat`

Alur program:
1. Menghitung homography eksak dari 4 titik.
2. Menerapkan warping gambar dengan matriks homography.
3. Menambahkan noise dan outlier, lalu estimasi H dengan `findHomography` + RANSAC.
4. Melakukan koreksi perspektif (bird's eye view).
5. Mentransformasikan titik dan mendekomposisi homography menjadi rotasi/terjemahan.

Output:
- Gambar warp, gambar koreksi perspektif, plot inlier/outlier, dan visualisasi error reprojection.

---

## 09_koreksi_perspektif_dokumen.py
Tujuan:
- Menerapkan homography untuk mengubah dokumen miring menjadi tampak datar.

Untuk apa:
- Simulasi scanner dokumen smartphone.

Fungsi utama:
- `cv2.findContours`, `cv2.approxPolyDP`, `cv2.getPerspectiveTransform`, `cv2.warpPerspective`, `cv2.adaptiveThreshold`

Alur program:
1. Memuat citra dokumen asli dan membuat simulasi dokumen miring di meja.
2. Preprocessing grayscale, blur, Canny, dan dilasi.
3. Menemukan kontur terbesar dan mengaproksimasi 4 sudut.
4. Mengurutkan sudut dengan fungsi `order_points`.
5. Menghitung homography dan warp agar dokumen menjadi datar.
6. Menerapkan threshold adaptif untuk efek scan.

Output:
- Gambar dokumen yang dikoreksi, edge, contour deteksi, dan hasil scan.

---

## 10_irls_robust_fitting.py
Tujuan:
- Menjelaskan Iteratively Reweighted Least Squares (IRLS) sebagai metode robust.

Untuk apa:
- Mengurangi pengaruh outlier dengan pembobotan iteratif.

Fungsi utama:
- `np.linalg.lstsq`, `np.linalg.solve`, `np.diag`, `cv2.fitLine`

Alur program:
1. Membuat data garis dengan outlier.
2. Mendefinisikan fungsi bobot robust: Huber, Tukey, dan Cauchy.
3. Mengimplementasikan IRLS: fit, hitung residual, update bobot, ulangi.
4. Membandingkan hasil OLS dan setiap metode robust.
5. Visualisasi garis dan fungsi bobot.

Output:
- Grafik perbandingan OLS vs Huber/Tukey/Cauchy.
- Bobot akhir dan dampak terhadap outlier.

---

## 11_regularisasi_ridge_lasso.py
Tujuan:
- Menjelaskan regularisasi Ridge (L2) dan Lasso (L1) untuk mencegah overfitting.

Untuk apa:
- Memilih model yang lebih sederhana dan stabil ketika data terbatas.

Fungsi utama:
- `np.linalg.solve`, `np.polyfit`, `np.polyval`.
- Implementasi `ridge_regression` dan `lasso_regression`.

Alur program:
1. Membuat data sinusoidal sedikit (15 titik) dengan noise.
2. Melakukan polynomial fitting tanpa regularisasi dan menunjukkan overfitting.
3. Mengimplementasikan ridge regression closed-form.
4. Mengimplementasikan lasso dengan coordinate descent.
5. Membandingkan MSE train/test dan koefisien.

Output:
- Plot perbandingan fit tanpa regularisasi, Ridge, dan Lasso.
- Informasi jumlah koefisien nol di Lasso.

---

## 12_fitting_ellips_kontur.py
Tujuan:
- Mempelajari fitting ellips, kotak area minimum, convex hull, dan aproksimasi kontur.

Untuk apa:
- Menyesuaikan bentuk geometris ke kontur hasil segmentasi.

Fungsi utama:
- `cv2.fitEllipse`, `cv2.fitEllipseAMS`, `cv2.fitEllipseDirect`
- `cv2.minAreaRect`, `cv2.minEnclosingCircle`, `cv2.convexHull`, `cv2.approxPolyDP`

Alur program:
1. Memuat gambar `koin.png` dan threshold untuk mengekstrak kontur.
2. Menemukan kontur dan menggambar setiap ellips yang di-fit.
3. Membandingkan tiga metode fit ellipse.
4. Menggambar minimum area rectangle dan hull konveks.
5. Mengilustrasikan efek epsilon pada aproksimasi poligon.

Output:
- Gambar ellips, perbandingan metode, bounding box rotasi, convex hull, dan poligon aproksimasi.

---

## 13_template_matching.py
Tujuan:
- Menjelaskan template matching dan bagaimana menemukan pola di gambar.

Untuk apa:
- Mendeteksi objek kecil dengan pencocokan template langsung.

Fungsi utama:
- `cv2.matchTemplate`, `cv2.minMaxLoc`
- Metode matching OpenCV: TM_CCOEFF, TM_CCORR, TM_SQDIFF, dan versi normalisasi.
- `cv2.rectangle` untuk menandai hasil.

Alur program:
1. Memuat gambar target dan template.
2. Mencoba beberapa metode matching.
3. Menemukan lokasi terbaik dan menggambar kotak.
4. Mendeteksi beberapa match dengan threshold.
5. Menerapkan Non-Maximum Suppression untuk menghapus deteksi tumpang tindih.

Output:
- Map skor kecocokan untuk beberapa metode.
- Gambar hasil matching tunggal dan multiple matching setelah NMS.

---

## 14_graph_cut_segmentation.py
Tujuan:
- Memahami graph cut segmentation melalui GrabCut dan watershed.

Untuk apa:
- Mengasingkan foreground/background secara otomatis.

Fungsi utama:
- `cv2.grabCut`, `cv2.GC_INIT_WITH_RECT`, `cv2.GC_INIT_WITH_MASK`
- `cv2.watershed`, `cv2.distanceTransform`, `cv2.connectedComponents`

Alur program:
1. Memuat gambar `koin.png`.
2. Menjalankan GrabCut dengan bounding rectangle.
3. Menjalankan GrabCut dengan mask manual.
4. Menjual hasil untuk berbagai jumlah iterasi.
5. Menunjukkan watershed segmentation dan prinsip energy minimization sederhana.

Output:
- Gambar segmentasi GrabCut rectangle dan mask.
- Gambar watershed dan contoh MRF dengan ICM.

---

## 15_kmeans_clustering.py
Tujuan:
- Mempelajari K-Means untuk clustering dan segmentasi warna.

Untuk apa:
- Mengelompokkan data, kuantisasi warna, dan segmentasi citra.

Fungsi utama:
- `cv2.kmeans` untuk clustering.
- `sklearn.cluster.KMeans` digunakan di beberapa variasi.

Alur program:
1. Demo K-Means manual pada data 2D.
2. Kuantisasi warna untuk mengurangi jumlah warna citra.
3. Segmentasi citra menggunakan posisi + warna sebagai fitur.
4. Metode elbow untuk memilih jumlah cluster optimal.

Output:
- Visualisasi hasil cluster 2D.
- Gambar kuantisasi warna dan segmentasi citra.
- Kurva elbow untuk memilih `k`.

---

## 16_kalman_filter_dasar.py
Tujuan:
- Menjelaskan prinsip Kalman Filter untuk estimasi state.

Untuk apa:
- Melacak sinyal dan posisi objek dalam kondisi berisik.

Fungsi utama:
- `cv2.KalmanFilter` untuk model state dan measurement.
- Kalman gain, prediksi, dan koreksi.

Alur program:
1. Demo manual 1D untuk sinyal berisik.
2. Demo 2D dengan `cv2.KalmanFilter` untuk tracking lingkaran.
3. Simulasi occlusion di mana measurement hilang sementara.
4. Menunjukkan pengaruh parameter `Q` dan `R`.

Output:
- Plot sinyal asli vs noisy vs estimasi.
- Visualisasi tracking dan prediksi saat occlusion.

---

## 17_convex_hull_shape_fitting.py
Tujuan:
- Mengenalkan convex hull, fitting garis, sekaligus shape fitting dasar.

Untuk apa:
- Menghitung boundary, bentuk penutup, dan fitting bentuk pada kontur.

Fungsi utama:
- `cv2.convexHull`, `cv2.convexityDefects`
- `cv2.fitLine`, `cv2.minAreaRect`, `cv2.minEnclosingCircle`, `cv2.fitEllipse`

Alur program:
1. Membuat titik acak dan menghitung convex hull.
2. Menampilkan daftar vertex hull.
3. Menguji `cv2.fitLine` dengan berbagai norm.
4. Menggunakan min area rectangle, min enclosing circle, dan fit ellipse.
5. Demonstrasi convexity defects.

Output:
- Gambar convex hull dan shape fitting.
- Perbandingan norm line fitting dan hasil deteksi defect.

---

## 18_cross_validation_model_selection.py
Tujuan:
- Menjelaskan cross-validation sebagai teknik memilih model yang tidak overfit.

Untuk apa:
- Memutuskan derajat polinomial terbaik atau nilai parameter RANSAC.

Fungsi utama:
- `np.polyfit`, `np.polyval`
- Implementasi manual K-Fold CV dan Leave-One-Out CV.

Alur program:
1. Membuat data sinusoidal berisik.
2. Melakukan fitting polinomial dengan berbagai derajat.
3. Menghitung K-Fold CV (5-fold) dan membandingkan error.
4. Menampilkan training error vs CV error.
5. Mencoba LOO CV dan CV untuk parameter RANSAC.

Output:
- Plot derajat polinomial dan MSE.
- Rekomendasi model terbaik berdasarkan CV.

---

## 19_denoising_optimasi.py
Tujuan:
- Menampilkan teknik denoising citra yang didasarkan pada optimasi energi.

Untuk apa:
- Mengurangi noise pada citra berwarna dan grayscale.

Fungsi utama:
- `cv2.fastNlMeansDenoising`, `cv2.fastNlMeansDenoisingColored`
- `cv2.bilateralFilter`, `cv2.medianBlur`, `cv2.GaussianBlur`
- Total variation denoising manual.

Alur program:
1. Memuat citra bersih dan menambahkan Gaussian + salt & pepper noise.
2. Menjalankan Non-Local Means denoising untuk grayscale dan warna.
3. Mengimplementasikan total variation denoising secara manual.
4. Menjalankan bilateral filter sebagai alternatif.
5. Membandingkan PSNR masing-masing metode.

Output:
- Hasil denoising untuk berbagai parameter.
- Rekomendasi metode terbaik untuk noise yang berbeda.

---

## 20_pipeline_gabungan.py
Tujuan:
- Menggabungkan banyak teknik fitting dan optimasi menjadi satu pipeline.

Untuk apa:
- Menunjukkan cara kerja alur komputer vision nyata dengan beberapa tahap.

Fungsi utama:
- `cv2.Canny`, `cv2.HoughLinesP`, `cv2.fitLine`, `cv2.ORB_create`, `cv2.BFMatcher`, `cv2.estimateAffine2D`
- `np.polyfit`, `np.random`, `time`

Alur program:
1. Pipeline 1: deteksi garis jalan, preprocessing, Hough, dan fitting garis robust.
2. Pipeline 2: membuat dua citra yang ditransformasi, feature matching, dan estimasi transformasi.
3. Pipeline 3: benchmark OLS vs RANSAC pada data garis dengan outlier.

Output:
- Gambar jalur yang difit line, overlay transformasi, dan laporan perbandingan metode fitting.

---

## Tips untuk yang Masih Awam
1. **Mulai dari 01 sampai 05**: mereka menjelaskan konsep fitting matematika dasar.
2. **Baca komentar dalam kode**: setiap skrip punya penjelasan langkah demi langkah.
3. **Jalankan skrip satu per satu**: lihat output gambar di `praktikum/output/`.
4. **Perhatikan parameter**: banyak teknik sensitif terhadap threshold, `lambda`, `dp`, dan `param2`.
5. **Pahami perbedaan:**
   - OLS = cocok untuk noise normal.
   - WLS = cocok untuk noise tidak seragam.
   - TLS = cocok untuk noise pada kedua variabel.
   - RANSAC = cocok untuk data dengan outlier.

## Cara Menjalankan
Buka terminal di folder `Modul05 - Model Fitting dan Optimasi/praktikum` lalu ketik:
```bash
python 01_ordinary_least_squares.py
```
Ulangi untuk setiap nomor file.

Jika ada file gambar hilang, jalankan `download_image.py` terlebih dahulu untuk mengunduh atau membuat aset input.

---

## Mengubah Gambar Input
Semua skrip di modul 05 menggunakan folder `praktikum/image/` sebagai sumber gambar. Beberapa skrip sekarang mendukung argumen command line untuk memilih gambar input secara langsung.

1. Gunakan `--input` untuk skrip yang memuat satu gambar.
2. Gunakan `--target` dan `--template` untuk `13_template_matching.py`.
3. Jika ingin menggunakan gambar di lokasi lain, ganti nilai path ke path absolut atau relatif yang sesuai.

Contoh penggunaan pada beberapa skrip:
```bash
cd "Modul05 - Model Fitting dan Optimasi/praktikum"
python 06_hough_transform_garis.py --input image/jalan.png --output_dir output/custom06
python 09_koreksi_perspektif_dokumen.py --input image/dokumen_asli.jpg --output_dir output/custom09
python 13_template_matching.py --target image/target.png --template image/template.png
python 19_denoising_optimasi.py --input image/clean_img.png --output_dir output/custom19
python 20_pipeline_gabungan.py --input image/jalan.png --output_dir output/custom20
```

Untuk skrip 01_ordinary_least_squares.py, gunakan:
```bash
python 01_ordinary_least_squares.py --image image/lena.jpg --output_dir output/custom01
```

Untuk skrip 15_kmeans_clustering.py, gunakan:
```bash
python 15_kmeans_clustering.py --input image/lena.jpg --output_dir output/custom15
```

> Semua skrip yang telah diperbarui kini mendukung `argparse`, sehingga Anda bisa memberi `--input` tanpa harus mengubah kode sumber.

---

## Struktur Folder Praktikum
- `praktikum/01_ordinary_least_squares.py`
- `praktikum/02_weighted_least_squares.py`
- ...
- `praktikum/custom_input_example.py`
- `praktikum/20_pipeline_gabungan.py`
- `praktikum/download_image.py`
- `praktikum/image/` (input gambar)
- `praktikum/output/` (hasil visualisasi)

Semoga penjelasan ini membantu Anda memahami setiap program di Modul 05 dengan cara yang mudah dan terstruktur.
