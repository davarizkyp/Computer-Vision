# Modul 6: Image Stitching dan Alignment

**Modul ini membahas metode-metode lanjutan untuk penggabungan multiple image untuk menghasilkan panorama dan aplikasi computer vision lainnya.**

---

## Daftar Isi

1. [Landasan Teori](#landasan-teori)
2. [Daftar Praktikum](#daftar-praktikum)
3. [Penjelasan Detail Setiap Praktikum](#penjelasan-detail-setiap-praktikum)
4. [Implementasi dan Hasil](#implementasi-dan-hasile)
5. [Kesimpulan](#kesimpulan)

---

## Landasan Teori

### Konsep Dasar Image Stitching

**Image Stitching** adalah proses digital yang melengkapi multiple gambar menjadi satu representasi gabungan yang utuh. Proses ini melibatkan beberapa tahap kritis:

1. **Feature Detection & Description** - Mengidentifikasi titik kunci yang konsisten
2. **Feature Matching** - Mencocokkan fitur antar image
3. **Homography Estimation** - Menghitung transformasi perspektif
4. **Image Warping** - Mengaplikasikan transformasi
5. **Blending** - Menyatukan boundary yang halus

### Persamaan Homografi

Homografi (H) adalah matriks 3×3 yang merepresentasikan transformasi perspektif:

```
[x']   [h00  h01  h02] [x]
[y'] = [h10  h11  h12] [y]
[w']   [h20  h21  h22] [w]

Dimana: (x,y) adalah koordinat sumber, (x',y') adalah koordinat tujuan
```

---

## Daftar Praktikum

| No | File | Judul | Kategori |
|----|------|-------|----------|
| 1 | 01_stitching_manual_pipeline.py | Image Stitching Manual Pipeline | Dasar |
| 2 | 02_opencv_stitcher_api.py | OpenCV Stitcher API | Dasar |
| 3 | 03_teknik_blending_perbandingan.py | Perbandingan Teknik Blending | Dasar |
| 4 | 04_multi_image_panorama.py | Multi-Image Panorama | Lanjutan |
| 5 | 05_cylindrical_projection.py | Cylindrical Projection | Lanjutan |
| 6 | 06_spherical_projection.py | Spherical Projection | Lanjutan |
| 7 | 07_bundle_adjustment_konsep.py | Bundle Adjustment (Konsep) | Lanjutan |
| 8 | 08_exposure_compensation.py | Exposure Compensation | Teknis |
| 9 | 09_seam_finding.py | Seam Finding | Teknis |
| 10 | 10_realtime_interactive_stitching.py | Real-Time Stitching | Teknis |
| 11 | 11_panorama_cropping_auto.py | Panorama Cropping Auto | Teknis |
| 12 | 12_homography_estimation_visualisasi.py | Homography Estimation & Visualisasi | Lanjutan |
| 13 | 13_image_registration.py | Image Registration | Lanjutan |
| 14 | 14_laplacian_pyramid_blending_detail.py | Laplacian Pyramid Blending | Teknis |
| 15 | 15_gain_compensation_manual.py | Gain Compensation Manual | Teknis |
| 16 | 16_seam_quality_evaluation.py | Evaluasi Kualitas Stitching | Teknis |
| 17 | 17_panorama_loop_closure.py | Panorama Loop Closure | Proyek |
| 18 | 18_document_stitching.py | Document Stitching | Proyek |
| 19 | 19_panorama_pipeline_lengkap.py | Panorama Pipeline Lengkap | Proyek |
| 20 | 20_proyek_panorama_app.py | Aplikasi Panorama | Proyek |

---

## Penjelasan Detail Setiap Praktikum

---

### PRACTIKUM 1: IMAGE STITCHING MANUAL PIPELINE

#### **Definisi**
Program ini menerapkan pipeline image stitching secara manual melalui pendekatan berbasis fitur. Pipeline ini mencakup deteksi fitur, matching, estimasi homografi, warping, dan compositing.

#### **Tujuan Penelitian**
- Menganalisis kinerja pipeline manual untuk image stitching
- Mengevaluasi dampak parameter RANSAC pada kualitas hasil
- Mengidentifikasi titik critical dalam proses stitching

#### **Metodologi**
1. **Feature Detection**: SIFT (Scale-Invariant Feature Transform) dengan parameter default
2. **Feature Matching**: FLANN-based matcher dengan KD-tree algoritma
3. **Ratio Test**: Lowe's ratio test dengan threshold 0.75
4. **Homography Estimation**: RANSAC dengan threshold 5.0 piksel
5. **Image Warping**: Perspective transformation menggunakan estimated homography

#### **Persamaan Matematis**
```
H = argmin_H Σ ||x_i' - H*x_i||²
```
Di mana H adalah homografi 3×3, x_i dan x_i' adalah pasangan titik korespondensi.

#### **Library yang Digunakan**
```python
import cv2
import numpy as np
import os
import matplotlib.pyplot as plt
import time
```

#### **Fungsi dan Metode Utama**

**`cv2.SIFT_create()`** — Membuat detektor fitur SIFT (Scale-Invariant Feature Transform). SIFT mendeteksi keypoints yang invariant terhadap skala, rotasi, dan pencahayaan. Setiap keypoint memiliki deskriptor 128-dimensi.

**`cv2.FlannBasedMatcher(index_params, search_params)`** — Membuat matcher berbasis FLANN (Fast Library for Approximate Nearest Neighbors). Parameter:
- `algorithm=FLANN_INDEX_KDTREE=1` — menggunakan algoritma KD-Tree
- `trees=5` — jumlah pohon pencarian
- `checks=50` — jumlah pencarian per node

**`cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, ransacReprojThreshold=5.0)`** — Mengestimasi matriks homography 3×3 dengan RANSAC. Threshold 5.0 piksel adalah toleransi error reprojection.

**`cv2.warpPerspective(img, H_final, (canvas_width, canvas_height))`** — Melakukan perspective warping pada seluruh gambar menggunakan matriks transformasi H_final.

**`cv2.drawMatches(img_left, kp_left, img_right, kp_right, matches, None, matchColor, flags)`** — Menggambar visualisasi hasil matching fitur.

**`cv2.perspectiveTransform(corners, H)`** — Mentransformasi koordinat titik menggunakan matriks homography H.

#### **Input Data**
- `pair_left.jpg` — Gambar kiri pasangan stitching (640×480 pixel)
- `pair_right.jpg` — Gambar kanan pasangan stitching (640×480 pixel)

#### **Output Hasil**
- `01_keypoints_kiri.jpg` — Visualisasi keypoints SIFT gambar kiri dengan `DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS`
- `01_keypoints_kanan.jpg` — Visualisasi keypoints SIFT gambar kanan
- `01_matches_visualisasi.jpg` — 50 kecocokan terbaik (sorted by distance)
- `01_matches_semua.jpg` — Semua kecocokan baik (good matches)
- `01_warped_kiri_saja.jpg` — Gambar kiri setelah di-warp ke koordinat gambar kanan
- `01_stitching_raw.jpg` — Hasil stitching tanpa blending (seam terlihat)
- `01_overlap_area.jpg` — Visualisasi area overlap (highlight merah pada overlap_mask)
- `01_grid_pipeline_manual.png` — Grid 2×3: keypoints, matches, warped, stitching, overlap (150 DPI)
- `01_grid_ratio_test.png` — Grid 1×3 perbandingan threshold ratio test (0.60, 0.75, 0.90)
- `01_matches_ratio_{0.60,0.75,0.90}.jpg` — Visualisasi matches per threshold

---

### PRACTIKUM 2: OPENCV STITCHER API

#### **Definisi**
Penggunaan kelas `cv2.Stitcher` dari OpenCV sebagai high-level API untuk proses image stitching yang telah terimplementasi secara optimal.

#### **Tujuan Penelitian**
- Mengevaluasi performa API siap pakai OpenCV
- Membandingkan hasil stitching dengan pendekatan manual
- Menganalisis efisiensi komputasi dan kualitas hasil

#### **Metodologi**
Dua mode operasi yang diteliti:
1. **PANORAMA MODE**: Untuk image dengan rotasi kamera
2. **SCANS MODE**: Untuk dokumen yang discan secara bertahap

#### **Parameter Konfigurasi**
```python
stitcher = cv2.Stitcher_create(cv2.Stitcher_PANORAMA)
status, panorama = stitcher.stitch(images)
```

#### **Output Evaluasi**
- Status return: `cv2.Stitcher_OK` (0), `ERR_NEED_MORE_IMGS` (1), `ERR_HOMOGRAPHY_EST_FAIL` (2)

#### **Input Data**
- `panorama_outdoor_1.jpg`
- `panorama_outdoor_2.jpg`
- `panorama_outdoor_3.jpg`

#### **Output Hasil**
- `2_panorama_auto.jpg`
- `2_panorama_scans.jpg`
- `2_performance_comparison.json`

---

### PRACTIKUM 3: PERBANDINGAN TEKNIK BLENDING

#### **Definisi**
Studi komparatif terhadap empat metode blending untuk menyelesaikan artifact di area gap antar image yang telah diwarping.

#### **Tujuan Penelitian**
- Mengkuantifikasi kualitas transisi di area overlap
- Menganalisis trade-off antara kecepatan dan kualitas
- Mengidentifikasi metode optimal untuk aplikasi tertentu

#### **Metode Blending yang Dibandingkan**

| Metode | Persamaan | Kompleksitas |
|--------|-------------|--------------|
| **No Blending** | Direct overwrite | O(1) |
| **Average Blend** | Rata-rata pixel | O(n) |
| **Feather Blend** | Distance transform weighting | O(n log n) |
| **Multi-band Blend** | Laplacian pyramid | O(n log n) |

#### **Metrik Evaluasi**
- Mean Squared Error (MSE)
- Structural Similarity Index (SSIM)
- Visual Inspection Score

#### **Input Data**
- `pair_left.jpg`
- `pair_right.jpg`

#### **Output Hasil**
- `3_blend_comparison_grid.jpg`
- `3_seam_visualization.png`
- `3_quality_metrics.csv`

---

### PRACTIKUM 4: MULTI-IMAGE PANORAMA

#### **Definisi**
Implementasi algoritma chaining homography untuk menggabungkan multiple image (>2) secara sequential dengan pemilihan referensi optimal.

#### **Tujuan Penelitian**
- Menganalisis akumulasi error dalam chain homography
- Mengevaluasi strategi referensi terhadap distorsi
- Mengoptimalkan urutan pemrosaan untuk hasil terbaik

#### **Algoritma Chain Homography**
```
H_kumulatif(i) = H_kumulatif(i+1) × H_pair(i)    untuk i < referensi
H_kumulatif(i) = H_kumulatif(i-1) × H_pair(i-1)^-1  untuk i > referensi
```

#### **Strategi Referensi**
Referensi dipilih sebagai image tengah untuk meminimalkan distorsi akumulasi:
```
Distorsi_total ≈ Σ ||H_ideal - H_terestimasi||²
```

#### **Input Data**
- `panorama_wide_1.jpg`
- `panorama_wide_2.jpg`
- `panorama_wide_3.jpg`
- `panorama_wide_4.jpg`
- `panorama_wide_5.jpg`

#### **Output Hasil**
- `4_panorama_chain.jpg`
- `4_error_accumulation.png`
- `4_alignment_visualization.jpg`

---

### PRACTIKUM 5: CYLINDRICAL PROJECTION

#### **Definisi**
Transformasi proyeksi cylindrical untuk mengurangi distorsi horizontal pada panorama wide-angle dengan memetakan gambar planar ke permukaan silinder menggunakan inverse mapping.

#### **Tujuan Penelitian**
- Menganalisis efektivitas cylindrical projection untuk panorama horizontal
- Mengkuantifikasi reduksi distorsi dibanding planar projection
- Mengevaluasi trade-off resolusi vs distorsi pada berbagai focal length

#### **Fungsi Utama**
**`cylindrical_warp(img, focal_length)`** — Membuat proyeksi cylindrical menggunakan inverse mapping:
```
x_planar = f * tan(x_centered / f) + cx
y_planar = y_centered / cos(x_centered / f) + cy
```
Dimana `x_centered = x - cx`, `y_centered = y - cy`, dan `cv2.remap()` digunakan untuk interpolasi bilinear.

**`cv2.remap(img, map_x, map_y, cv2.INTER_LINEAR)`** — Melakukan inverse mapping dengan interpolasi bilinear. `map_x` dan `map_y` adalah matriks yang menyimpan koordinat sumber untuk setiap piksel tujuan.

**`np.meshgrid(np.arange(h), np.arange(w), indexing='ij')`** — Membuat grid koordinat 2D untuk operasi vektoral pada seluruh piksel.

**`cv2.distanceTransform(mask, cv2.DIST_L2, 5)`** — Menghitung jarak Euclidean dari setiap piksel mask ke tepi terdekat, digunakan untuk feather blending weight.

#### **Persamaan Proyeksi**
```
Forward Cylindrical:
  x' = f * arctan((x - cx) / f)
  y' = f * (y - cy) / sqrt((x-cx)^2 + f^2)

Inverse (untuk remap):
  x = f * tan(x'/f) + cx
  y = y'/cos(x'/f) + cy
```

#### **Estimasi Focal Length**
```
f ≈ lebar_image (default)
f = lebar_image / (2*pi)  untuk full 360° panorama
f = lebar_image / 4       untuk panorama 180°
```

#### **Parameter Eksperimen**
- `focal_lengths = [200, 400, 600, 800, 1000]` — Array focal length untuk uji sensitivitas
- `FLANN_INDEX_KDTREE = 1` — algoritma KD-tree untuk FLANN matcher
- `trees=5, checks=50` — parameter pencarian FLANN
- `cv2.RANSAC, threshold=5.0` — RANSAC untuk estimasi homography
- `ratio_test = 0.75` — Lowe's ratio threshold
- `MAX_CANVAS = 6000` — batas maksimal ukuran canvas

#### **Input Data**
- `panorama_outdoor_1.jpg`, `panorama_outdoor_2.jpg`, `panorama_outdoor_3.jpg`
- `grid_test.jpg` — Grid test untuk visualisasi distorsi

#### **Output Hasil**
- `05_focal_{200,400,600,800,1000}.jpg` — Hasil cylindrical warp per focal length
- `05_cylindrical_{1,2,3}.jpg` — Gambar individual setelah cylindrical warp
- `05_stitching_cylindrical.jpg` — Panorama hasil stitching cylindrical (average blend)
- `05_stitching_cylindrical_feather.jpg` — Panorama dengan feather blending
- `05_stitching_planar.jpg` — Panorama planar untuk perbandingan
- `05_grid_focal_length.png` — Grid 2×3 perbandingan focal length
- `05_grid_planar_vs_cylindrical.png` — Grid 2×2 perbandingan planar vs cylindrical
- `05_grid_test_cylindrical.png` — Visualisasi distorsi grid

#### **Langkah-Langkah Percobaan**
1. Implementasi fungsi `cylindrical_warp()` dengan inverse mapping
2. Memuat 3 gambar panorama outdoor
3. Menguji berbagai focal length (200–1000) pada gambar pertama
4. Visualisasi grid test pada cylindrical coords
5. Melakukan cylindrical warp pada semua gambar
6. Feature matching dengan SIFT + FLANN pada gambar cylindrical
7. Estimasi translasi kumulatif dari rata-rata inlier displacement
8. Stitching dengan translasi + average blending
9. Stitching dengan feather blending (distanceTransform)
10. Stitching planar menggunakan cv2.Stitcher_create() untuk baseline
11. Analisis distorsi tepi (black pixel ratio)
12. Membuat grid perbandingan focal length dan planar vs cylindrical

---

### PRACTIKUM 6: SPHERICAL PROJECTION

#### **Definisi**
Ekstensi cylindrical projection yang memetakan gambar planar ke permukaan bola, cocok untuk full 360° coverage. Proyeksi spherical menggunakan dua sudut (theta dan phi) untuk merepresentasikan posisi pada bola.

#### **Tujuan Penelitian**
- Membandingkan ketiga proyeksi: planar, cylindrical, spherical
- Menganalisis distorsi pada grid test untuk setiap proyeksi
- Mengevaluasi coverage angle dan distorsi vertikal/horizontal
- Mengidentifikasi aplikasi optimal untuk masing-masing proyeksi

#### **Fungsi Utama**
**`spherical_warp(img, focal_length)`** — Proyeksi spherical menggunakan inverse mapping:
```
theta = x_centered / f
phi   = y_centered / f
x_planar = f * tan(theta) + cx
y_planar = f * tan(phi) / cos(theta) + cy
```

**`cylindrical_warp(img, focal_length)`** — Proyeksi cylindrical (sama dengan praktikum 5) untuk perbandingan.

**`planar_warp(img, focal_length=None)`** — Identity warp tanpa transformasi sebagai baseline.

**`hitung_translasi(images_list, label)`** — Menghitung translasi (tx, ty) antar pasangan gambar dari rata-rata displacement inlier RANSAC.

**`stitch_with_translation(images_list, translations)`** — Melakukan stitching menggunakan translasi kumulatif dengan feather blending berbasis distanceTransform.

**`analisis_distorsi_tepi(img, label)`** — Mengukur distorsi tepi dengan menghitung rasio piksel hitam pada strip kiri dan kanan panorama.

#### **Tiga Proyeksi yang Dibandingkan**

| Proyeksi | Model | Sudut Coverage | Distorsi Horizontal | Distorsi Vertikal |
|----------|-------|-----------------|---------------------|---------------------|
| Planar | Identity (tanpa transformasi) | 180° | Tinggi di tepi | Tinggi di tepi |
| Cylindrical | x' = f·arctan((x-cx)/f) | 180° | Rendah (hanya 1 sumbu kelengkungan) | Tinggi |
| Spherical | theta = arctan((x-cx)/f), phi = arctan((y-cy)/sqrt(...)) | 360° | Rendah | Rendah |

#### **Parameter Konfigurasi**
- `optimal_focal = outdoor_images[0].shape[1]` — Estimasi focal length = lebar gambar
- `focal_lengths = [200, 400, 600, 800, 1000]` — Test focal length untuk analisis sensitivitas
- `demo_focal = 400` — Focal length demonstrasi untuk grid test
- `cv2.Inter_Linear` — Interpolasi bilinear untuk remap
- `ratio_test = 0.75` — Lowe's ratio threshold
- `strip_w = min(60, w // 8)` — Lebar strip untuk analisis distorsi tepi

#### **Analisis Distorsi**
- **Distorsi Horizontal**: dihitung dari rasio piksel hitam pada strip kiri/kanan
- **Distorsi Vertikal**: diamati dari kelengkungan garis horizontal pada grid test
- Metrik: `rasio_kiri = hitam_kiri / total_strip * 100`

#### **Input Data**
- `panorama_outdoor_1.jpg`, `panorama_outdoor_2.jpg`, `panorama_outdoor_3.jpg`
- `grid_test.jpg` — Grid dengan garis lurus dan landmark

#### **Output Hasil**
- `06_grid_planar.jpg`, `06_grid_cylindrical.jpg`, `06_grid_spherical.jpg` — Distorsi grid test
- `06_spherical_{1,2,3}.jpg` — Gambar spherical individual
- `06_stitching_spherical.jpg`, `06_stitching_cylindrical.jpg`, `06_stitching_planar.jpg` — Hasil stitching
- `06_grid_lines_planar/cylindrical/spherical.jpg` — Grid garis untuk visualisasi kelengkungan
- `06_grid_perbandingan_3_proyeksi.png` — Grid 3 baris perbandingan stitching
- `06_grid_distorsi_3_proyeksi.png` — Grid 2×3 distorsi grid
- `06_grid_focal_length_spherical.png` — Grid 2×3 efek focal length spherical
- `06_spherical_focal_{200..1000}.jpg` — Test focal length individual

#### **Langkah-Langkah Percobaan**
1. Implementasi `spherical_warp()`, `cylindrical_warp()`, `planar_warp()`
2. Memuat/membuat grid test secara otomatis jika tidak ada
3. Terapkan 3 proyeksi pada grid test untuk visualisasi distorsi
4. Memuat 3 gambar panorama outdoor
5. Terapkan spherical warp pada semua gambar dengan optimal_focal
6. Feature matching dan estimasi translasi untuk spherical dan cylindrical
7. Stitching menggunakan `stitch_with_translation()` dengan feather blending
8. Stitching planar menggunakan Stitcher API sebagai baseline
9. Crop black borders dari semua hasil stitching
10. Analisis distorsi tepi (rasio piksel hitam) untuk 3 proyeksi
11. Uji efek focal length pada spherical warp (5 variasi)
12. Visualisasi grid perbandingan 3 proyeksi stitching dan distorsi

---

### PRACTIKUM 7: BUNDLE ADJUSTMENT (KONSEP)

#### **Definisi**
Studi konseptual bundle adjustment sebagai optimasi global parameter kamera untuk meminimalkan reprojection error. Membandingkan chain homography (akumulasi error lokal) dengan OpenCV Stitcher yang mengintegrasikan BA secara internal.

#### **Tujuan Penelitian**
- Menganalisis masalah drift/akumulasi error dalam chain homography
- Mengukur reprojection error sebagai metrik kualitas alignment
- Mengevaluasi efektivitas BA dalam distribusi error secara global
- Mengidentifikasi hubungan antara jumlah gambar dan akumulasi error

#### **Fungsi Utama**
**`hitung_homography(img_src, img_dst, label)`** — Pipeline SIFT + FLANN + Lowe's ratio test + RANSAC. Returns H (3×3), n_inlier, n_match, inlier_src, inlier_dst.

**`cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)`** — Estimasi homography 3×3 dengan RANSAC, threshold 5.0 piksel.

**`cv2.perspectiveTransform(src_pts, H)`** — Transformasi array titik menggunakan homography H, digunakan untuk menghitung reprojection error.

**`hitung_reprojection_error_global(images, homographies_to_ref, ref_idx)`** — Menghitung reprojection error global:
1. Transformasi fitur dari setiap gambar ke ruang referensi
2. Hitung jarak Euclidean: `||pts1_ref - pts2_ref||₂`
3. Rata-rata error per pasangan

**Chain Homography (Metode A)**:
```
H_to_ref[ref_idx] = I (identity)
H_to_ref[i] = H_to_ref[i+1] @ H(i→i+1)   untuk i < ref_idx
H_to_ref[i] = H_to_ref[i-1] @ inv(H(i-1→i))  untuk i > ref_idx
```

#### **Strategi Referensi**
Gambar tengah (`ref_idx = n_images // 2`) dipilih sebagai referensi untuk meminimaskan akumulasi error.

#### **Parameter Eksperimen**
- `n_images = 5` —panorama_wide_{1..5}.jpg
- `cv2.RANSAC, reprojThreshold=5.0` — RANSAC threshold
- `FLANN_INDEX_KDTREE=1, trees=5, checks=50` — FLANN configuration
- `ratio_test=0.75` — Lowe's ratio
- Canvas limit: `MAX 8000×4000`

#### **Input Data**
- `panorama_wide_1.jpg` sampai `panorama_wide_5.jpg`

#### **Output Hasil**
- `07_chain_homography_no_ba.jpg` — Hasil stitching tanpa BA
- `07_stitcher_with_ba.jpg` — Hasil stitching dengan OpenCV Stitcher (BA internal)
- `07_chain_{3,4,5}img.jpg` — Subset 3/4/5 gambar dengan chain homography
- `07_stitcher_{3,4,5}img.jpg` — Subset dengan Stitcher API
- `07_grid_comparison_ba.png` — Side-by-side perbandingan metode A vs B
- `07_grid_reprojection_error.png` — Grafik error per pasangan dan vs jumlah gambar
- `07_grid_n_images_comparison.png` — Grid 3×2 perbandingan 3/4/5 gambar
- `07_grid_zoom_alignment.png` — Zoom area tengah untuk detail alignment
- `07_zoom_tengah_chain.jpg`, `07_zoom_tengah_stitcher.jpg` — Zoom individual

#### **Langkah-Langkah Percobaan**
1. Memuat 5 gambar panorama wide
2. Hitung pairwise homography + reprojection error per pasangan
3. Bangun chain homography ke gambar referensi tengah
4. Stitching manual dengan averaging blend (Metode A)
5. Stitching dengan OpenCV Stitcher (Metode B, BA built-in)
6. Hitung reprojection error global: transformasi semua fitur ke ruang referensi
7. Visualisasi side-by-side + overlay error metrics
8. Zoom area tengah untuk inspeksi detail alignment
9. Analisis efektif jumlah gambar (3, 4, 5) pada akumulasi error
10. Grid perbandingan + grafik error vs n_images

---

### PRACTIKUM 8: EXPOSURE COMPENSATION

#### **Definisi**
Teknik penyeimbangan brightness antar gambar pada panorama yang memiliki perbedaan eksposur (dark, normal, bright). Perbedaan eksposur menyebabkan seam brightness yang terlihat jelas pada area overlap.

#### **Tujuan Penelitian**
- Menganalisis perbedaan eksposur dan dampaknya pada seam visibility
- Mengevaluasi 3 metode kompensasi: tanpa, global gain, block-based gain
- Mengukur efektivitas OpenCV Stitcher (built-in exposure compensation)
- Mengkuantifikasi perbaikan histogram setelah kompensasi

#### **Fungsi Utama**
**`hitung_homography(img_src, img_dst)`** — Pipeline SIFT + FLANN + ratio test (0.75) + RANSAC.

**`gain_compensation_global(images, ref_idx=1)`** — Kompensasi global brightness:
```
gain_i = mean_gray_ref / mean_gray_i
compensated = np.clip(img * gain_i, 0, 255)
```

**`gain_compensation_blocks(images, ref_idx=1, block_size=64)`** — Kompensasi per blok 64×64:
```
gain_block = ref_block_mean / block_mean
gain = np.clip(gain_block, 0.3, 3.0)  # Clipping untuk mencegah ekstrem
result[y1:y2, x1:x2] = np.clip(region * gain, 0, 255)
```

**`cv2.calcHist([gray], [0], None, [256], [0, 256])`** — Menghitung histogram intensitas grayscale (256 bin).

**`cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))`** — Adaptive histogram equalization (digunakan dalam praktikum lain, AVAILABLE di OpenCV).

#### **Tiga Metode yang Dibandingkan**

| Metode | Prinsip | Kelebihan | Kekurangan |
|--------|---------|-----------|------------|
| Tanpa Kompensasi | Direct averaging | Sederhana | Seam brightness terlihat |
| Global Gain | Rasio brightness global | Cepat, seragam | Tidak handle lokal variation |
| Block-Based Gain (64×64) | Gain berbeda per blok | Koreksi lokal | Lebih lambat, boundary artfak |
| Stitcher API | Built-in BA + exp. comp. | Otomatis, terbaik | Black box |

#### **Input Data**
- `exposure_dark_1.jpg` — Gambar under-exposed
- `exposure_normal_2.jpg` — Gambar referensi normal
- `exposure_bright_3.jpg` — Gambar over-exposed

#### **Output Hasil**
- `08_stitch_no_compensation.jpg` — Panorama tanpa kompensasi (baseline buruk)
- `08_compensated_global_{dark,normal,bright}.jpg` — Hasil global gain
- `08_stitch_global_gain.jpg` — Panorama dengan global gain
- `08_compensated_blocks_{dark,normal,bright}.jpg` — Hasil block-based gain
- `08_stitch_block_gain.jpg` — Panorama dengan block gain
- `08_stitch_stitcher_auto.jpg` — Panorama OpenCV Stitcher (auto)
- `08_stitch_normal_reference.jpg` — Stitching gambar normal outdoor
- `08_grid_histogram_comparison.png` — Grid 3×3 histogram sebelum/setelah
- `08_grid_stitching_comparison.png` — Grid 2×2 perbandingan 4 metode
- `08_grid_before_after_compensation.png` — Grid 3×3 original vs kompensasi

#### **Langkah-Langkah Percobaan**
1. Memuat 3 gambar dengan exposure berbeda (dark/normal/bright)
2. Analisis brightness: mean grayscale, mean V-channel HSV, std, range
3. Hitung histogram sebelum kompensasi
4. Stitching tanpa kompensasi sebagai baseline (canvas 6000×3000)
5. Implementasi dan terapkan global gain compensation
6. Stitching dengan global gain + hitung homography pada gambar terkompensasi
7. Implementasi block-based gain compensation (block_size=64, clip [0.3, 3.0])
8. Stitching dengan block-based gain
9. Stitching dengan OpenCV Stitcher (otomatis, termasuk BA + exp. comp.)
10. Hitung histogram setelah kompensasi (global dan block)
11. Tes tambahan pada gambar outdoor normal sebagai referensi
12. Grid perbandingan histogram, stitching results, dan before/after

---

### PRACTIKUM 9: SEAM FINDING

#### **Definisi**
Algoritma untuk menentukan lokasi optimal (seam path) di area overlap antar gambar yang telah di-warp, agar perbedaan antar gambar tidak terlihat. Seam finding menentukan di mana dua gambar akan "dipotong" dan digabungkan.

#### **Tujuan Penelitian**
- Mengidentifikasi konten informasi di area overlap untuk optimasi seam
- Membandingkan 3 strategi seam: Voronoi/midline, minimum difference, minimum difference + smoothing
- Mengevaluasi dampak GaussianBlur pada cost map
- Mengoptimalkan path seam untuk minim perbedaan visual

#### **Fungsi Utama**
**`cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)`** — Menemukan kontur area overlap untuk validasi.

**`cv2.distanceTransform(mask_overlap, cv2.DIST_L2, 5)`** — Distance transform untuk Voronoi seam (menghitung jarak ke tepi overlap).

**`cv2.GaussianBlur(diff, (5,5), 0)`** — Smoothing difference map sebelum minimum path finding untuk menghindari noise.

**Seam Finding Strategies**:
1. **Voronoi Seam (midline)**: `seam = argmin |distance_to_left_edge - distance_to_right_edge|`
2. **Minimum Difference Seam**: `seam = argmin |I_left(x,y) - I_right(x,y)|` per row
3. **Smoothed Minimum Difference**: Minimum difference setelah GaussianBlur untuk path yang lebih smooth

#### **Algoritma Seam Finding**

| Strategi | Cost Function | Kompleksitas | Kualitas Visual |
|----------|---------------|--------------|-----------------|
| Voronoi/Midline | Distance transform | O(n) | Cukup (tidak consider konten) |
| Min Difference | `Σ |I₁(p) - I₂(p)| ` | O(n·w) | Baik (raw, bisa noisy) |
| Min Diff + Blur | Min diff + smoothing | O(n·w) | Terbaik (smooth, konten-aware) |

#### **Parameter Eksperimen**
- RANSAC threshold: 5.0 piksel
- Lowe's ratio: 0.75
- GaussianBlur kernel: (5,5) — untuk smoothing difference map
- Canvas: diminta manual seleksi ukuran

#### **Input Data**
- `pair_left.jpg`, `pair_right.jpg` — Gambar pasangan stitching
- Homography: H_right_to_left (dari kanan ke kiri)

#### **Output Hasil**
- `09_warped_left.jpg`, `09_warped_right.jpg` — Gambar yang telah di-warp ke canvas bersama
- `09_overlap_mask.jpg` — Mask area overlap (highlight merah)
- `09_difference_map.jpg` — Peta perbedaan pixel antar gambar di overlap
- `09_distance_transform.jpg` — Voronoi distance transform
- `09_seam_voronoi.jpg` — Seam dengan strategi Voronoi (jalur biru)
- `09_seam_min_diff_raw.jpg` — Seam minimum difference (tanpa smoothing)
- `09_seam_min_diff_smooth.jpg` — Seam minimum difference + GaussianBlur
- `09_result_voronoi_blend.jpg` — Hasil stitching + seam finding + blending per strategi
- `09_comparison_grid.jpg` — Grid perbandingan semua strategi
- `09_seam_analysis.csv` — Analisis detail seam (panjang, mean diff, std diff)

#### **Langkah-Langkah Percobaan**
1. Memuat gambar pair_left.jpg dan pair_right.jpg
2. Hitung homography H_right_to_left dengan SIFT + FLANN + RANSAC
3. Tentukan ukuran canvas dari perspectiveTransform sudut
4. Warp kedua gambar ke canvas bersama
5. Buat overlap mask dari area non-hitam kedua gambar
6. Hitung difference map: `|I_left - I_right|` di area overlap
7. Implementasi 3 strategi seam finding
8. Gambar seam path (polyline biru) pada gambar hasil
9. Lakukan blending sesuai seam (copy kiri hingga seam, kanan setelah seam)
10. Grid perbandingan visual + evaluasi kuantitatif (CSV)

### PRACTIKUM 10: REAL-TIME / INTERACTIVE STITCHING

#### **Definisi**
Implementasi pipeline stitching yang dioptimalkan untuk throughput tinggi (>10 FPS) menggunakan ORB (Oriented FAST and Rotated BRIEF) sebagai pengganti SIFT untuk kecepatan real-time, dengan simulasi frame video dari gambar panorama yang ada.

#### **Tujuan Penelitian**
- Menganalisis kompromi kecepatan vs kualitas: ORB vs SIFT
- Mengukur FPS dan latency setiap tahap pipeline
- Mengevaluasi homography caching untuk stabilisasi real-time
- Mengidentifikasi kelayakan ORB untuk aplikasi video

#### **Kelas Utama: FastStitcher**
```python
class FastStitcher:
    def __init__(self, n_features=1000, match_threshold=0.75):
        self.orb = cv2.ORB_create(nfeatures=1000)
        self.bf = cv2.BFMatcher(cv2.NORM_HAMMING)
        self.cached_H = None
        self.cache_inlier_count = 0
```

#### **Fungsi Utama**
- **`cv2.ORB_create(nfeatures=1000)`** — Detektor fitur cepat (FAST + BRIEF). Deskriptor binary uint8, nfeatures membatasi jumlah keypoints maksimum.
- **`cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)`** — Matcher brute-force dengan Hamming distance untuk deskriptor binary.
- **Homography Caching**: `self.cached_H` menyimpan H terakhir, diupdate hanya jika `inlier_count > threshold` untuk stabilisasi.
- **Feather Blending**: `cv2.distanceTransform(mask, cv2.DIST_L2, 5)` → normalisasi → weighted averaging.

#### **Pipeline Real-Time**
```
detect (ORB) → match (BFMatcher) → ratio test (0.75) → 
findHomography (RANSAC 5.0) → warpPerspective → 
feather blend (distanceTransform) → FPS measurement
```

#### **Perbandingan Detektor**

| Detector | Deskriptor | Matcher | Rel. Speed | Akurasi |
|----------|-----------|---------|------------|---------|
| SIFT | 128-D float | FLANN (KD-tree) | 1.0x | Tinggi |
| ORB | 256-bit binary | BFMatcher (Hamming) | ~10x | Sedang |
| FAST+BRIEF | 128-bit binary | BFMatcher (Hamming) | ~15x | Rendah |

#### **Parameter Konfigurasi**
- `n_features=1000` — Jumlah fitur ORB maksimum
- `match_threshold=0.75` — Lowe's ratio threshold
- `cv2.RANSAC, threshold=5.0` — RANSAC untuk homography
- `cv2.DIST_L2, 5` — Distance transform untuk feather blending

#### **Input Data**
- `panorama_outdoor_{1,2,3}.jpg` — Simulasi frame video (prioritas 1)
- `pair_left.jpg`, `pair_right.jpg` — Fallback frame (prioritas 2)

#### **Output Hasil**
- `10_realtime_result.jpg` — Stitching frame terakhir
- `10_fps_measurement.csv` — CSV: frame_id, fps, latency, cache_hit, matches, inliers
- `10_quality_vs_speed.png` — Grafik perbandingan kecepatan vs kualitas
- `10_performance_report.txt` — Ringkasan: min/avg/max FPS, total cache hits

#### **Langkah-Langkah Percobaan**
1. Konfigurasi mode operasi (default: simulation untuk konsistensi output)
2. Deteksi ketersediaan webcam (`cv2.VideoCapture(0)`)
3. Memuat frame simulasi dari panorama_outdoor_*.jpg
4. Inisialisasi `FastStitcher` dengan ORB (n_features=1000)
5. Set frame referensi pertama: detect ORB keypoints + descriptors
6. Loop stitching: setiap frame baru → ORB detect → match → homography → warp → FPS measurement
7. Implementasi homography caching (update hanya jika inlier > threshold)
8. Feather blending menggunakan distanceTransform untuk compositing
9. Logging: total_frames, cache_hits, latency, matches, inliers
10. Simpan CSV measurement + grafik performa + frame hasil akhir

---

### PRACTIKUM 11: PANORAMA CROPPING AUTO

#### **Definisi**
Algoritma untuk secara otomatis mendeteksi dan menghilangkan border hitam (invalid area) dari panorama hasil stitching. Area hitam muncul akibat warping perspektif di tepi gambar dan perlu dihilangkan agar hasil akhir terlihat rapi.

#### **Tujuan Penelitian**
- Mengidentifikasi region valid (non-hitam) menggunakan thresholding + findContours
- Mengoptimalkan ukuran output dengan auto-cropping
- Mempertahankan konten utama/maksimal area valid
- Membandingkan berbagai strategi cropping

#### **Fungsi dan Metode Utama**
- **`cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)`** — Binary threshold untuk membedakan piksel valid (T>1) dari border hitam. Threshold 1 digunakan karena border hitam adalah nilai 0 murni.
- **`cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)`** — Menemukan kontur area non-hitam (valid). `RETR_EXTERNAL` hanya mengambil kontur terluar.
- **`cv2.boundingRect(largest_contour)`** — Mendapatkan bounding rectangle dari kontur terbesar sebagai area crop.
- **`cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)`** — Operasi closing untuk menghubungkan area valid yang terputus.
- **`cv2.erode(mask, kernel)`** — Erosi untuk memperkecil area mask jika ingin crop lebih ketat.
- **`cv2.bitwise_and(img, mask)`** — Masking area valid dari panorama.

#### **Algoritma Deteksi Border (3 Metode)**

| Metode | Deskripsi | Kelebihan | Kekurangan |
|--------|-----------|-----------|------------|
| Simple BoundingRect | Cari kontur terbesar, lakukan boundingRect | Cepat, sederhana | Bisa terlalu longgar |
| Morphological Crop | Closing + erode pada mask, lalu boundingRect | Membersihkan noise kecil | Perlu tuning kernel size |
| Maximum Inscribed Rectangle | Cari rectangles terbesar di dalam mask | Optimal area | Lebih lambat |

#### **Parameter Default**
- Threshold: 1 (piksel dengan intensitas < 1 dianggap hitam/border)
- `cv2.RETR_EXTERNAL` — Hanya kontur terluar
- `cv2.CHAIN_APPROX_SIMPLE` — Kompresi kontur
- Kernel morfologi: `np.ones((5,5), np.uint8)`

#### **Input Data**
- Panorama mentah dari praktikum 10 (hasil stitching dengan border hitam)

#### **Output Hasil**
- `11_cropped_panorama.jpg` — Panorama setelah auto-crop
- `11_crop_visualization.png` — Visualisasi boundingRect (kotak merah) pada panorama
- `11_size_comparison.json` — Perbandingan ukuran sebelum/sesudah crop
- `11_method_comparison.png` — Grid 1×3 perbandingan ketiga metode cropping

#### **Langkah-Langkah Percobaan**
1. Memuat panorama mentah (dengan border hitam) dari praktikum sebelumnya
2. Implementasi metode 1: Simple threshold + findContours + boundingRect
3. Implementasi metode 2: Morphological closing + erode + findContours
4. Implementasi metode 3: Maximum inscribed rectangle search
5. Terapkan ketiga metode pada panorama yang sama
6. Bandingkan ukuran hasil crop dan konten yang terpotong
7. Simpan hasil crop + visualisasi boundingRect + JSON comparison
---

### PRACTIKUM 12: HOMOGRAPHY ESTIMATION DAN VISUALISASI

#### **Definisi**
Studi mendalam tentang struktur matriks homografi 3×3, estimasi homography dari 4 titik (exact solution) maupun dari banyak korespondensi (over-determined dengan RANSAC), serta dekomposisi komponen transformasi (translasi, rotasi, skala, shear, perspektif).

#### **Tujuan Penelitian**
- Menganalisis 8 Degrees of Freedom (DOF) matriks H 3×3
- Mengkuantifikasi kontribusi setiap parameter hᵢⱼ pada transformasi
- Mengidentifikasi sensitivity homography terhadap noise dan jumlah korespondensi
- Membandingkan `cv2.getPerspectiveTransform()` (4 titik exact) vs `cv2.findHomography()` (RANSAC, over-determined)

#### **Dekomposisi Homografi**
```
H = [s·R  t]
    [vᵀ   1]
```
- `s` = skala (rata-rata singular values dari sub-matriks A = H[:2,:2])
- `R` = rotasi (dari SVD: `R = U @ Vt`)
- `t` = translasi (kolom 2, baris 0–1: tx=H[0,2], ty=H[1,2])
- `v` = vektor perspektif (baris 2: v1=H[2,0], v2=H[2,1])

#### **Analisis 8 DOF Matriks H**
```
H = | h00  h01  h02 |   h01 = shear-x,  h02 = translasi-x
    | h10  h11  h12 |   h10 = shear-y,  h12 = translasi-y  
    | h20  h21  h22 |   h20, h21 = perspektif x,y
                        h00, h11 = skala-x, skala-y
                        h22 = scale normalization (biasanya 1)
```

#### **Fungsi dan Metode Utama**
- **`cv2.getPerspectiveTransform(src_4pts, dst_4pts)`** — Menghitung homography EKSAK dari 4 pasangan titik (8 persamaan, 8 DOF). Hasil: matriks 3×3.
- **`cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)`** — Estimasi homography dari banyak korespondensi (>4) dengan RANSAC. Threshold 5.0 piksel menentukan outlier.
- **`np.linalg.svd(A)`** — SVD pada sub-matriks A = H[:2,:2] untuk dekomposisi skala dan rotasi: `A = U @ S @ Vt`.
- **`cv2.perspectiveTransform(corners, H)`** — Transformasi sudut gambar untuk menentukan ukuran canvas.
- **`cv2.warpPerspective(img, T_offset @ H, (out_w, out_h))`** — Warping gambar menggunakan homography + translasi offset.

#### **Input Data**
- `grid_test.jpg` — Gambar grid dengan garis lurus (untuk visualisasi distorsi)
- `pair_left.jpg`, `pair_right.jpg` — Untuk SIFT matching + homography estimation

#### **Output Hasil**
- `12_warped_4point.jpg` — Gambar hasil warp 4-point exact
- `12_homography_matrix.txt` — Matriks H 3×3 dalam format yang mudah dibaca
- `12_dof_visualization.png` — Visualisasi efek setiap DOF secara individual
- `12_noise_sensitivity.png` — Grafik error vs noise level
- `12_decomposition_details.json` — Detail dekomposisi: tx, ty, skala, rotasi, perspektif
- `12_comparison_4point_vs_ransac.png` — Perbandingan exact vs RANSAC

#### **Langkah-Langkah Percobaan**
1. Implementasi 4-point exact solution menggunakan `cv2.getPerspectiveTransform()` dari sudut grid → trapesium
2. Tampilkan matriks H 3×3 dan pasangan titik korespondensi
3. Warp grid test menggunakan H_4point + translasi offset
4. Implementasi dekomposisi homography: normalize H (H[2,2]=1), ekstrak tx, ty, A[:2,:2], SVD pada A untuk skala+rotasi, ekstrak v1, v2 (perspektif)
5. Uji sensitivity terhadap noise: tambahkan Gaussian noise pada titik input, hitung perubahan H
6. Visualisasi efek masing-masing DOF (h00, h01, h02, h10, h11, h12, h20, h21)
7. Perbandingan: exact 4-point vs over-determined RANSAC pada pair images
---

---

### PRACTIKUM 13: IMAGE REGISTRATION (PENYELARASAN GAMBAR)

#### **Definisi**
Proses menyelaraskan dua atau lebih gambar yang diambil pada waktu berbeda atau kondisi berbeda menjadi satu koordinat yang konsisten. Membandingkan feature-based registration (SIFT + homography) dengan ECC (Enhanced Correlation Coefficient) yang berbasis intensitas.

#### **Tujuan Penelitian**
- Membandingkan metode feature-based vs intensitas-based (ECC)
- Mengevaluasi kemampuan registrasi untuk berbagai mode transformasi
- Mengidentifikasi metode optimal untuk aplikasi tertentu
- Menganalisis trade-off akurasi vs kecepatan per mode

#### **Fungsi Utama**
**`cv2.findTransformECC(gray_ref, gray_src, warp_matrix, mode, criteria)`** — Estimasi transformasi ECC secara iteratif:
- `mode=cv2.MOTION_TRANSLATION` — 2 DOF (tx, ty)
- `mode=cv2.MOTION_EUCLIDEAN` — 3 DOF (rotasi + translasi)
- `mode=cv2.MOTION_AFFINE` — 6 DOF (skala, shear, rotasi, translasi)
- `mode=cv2.MOTION_HOMOGRAPHY` — 8 DOF (perspektif penuh)
- `criteria=(TERM_CRITERIA_EPS + TERM_CRITERIA_COUNT, maxCount=1000, epsilon=1e-6)`
- Returns: `(cc, warp_matrix)` — cc = Enhanced Correlation Coefficient (0-1, 1=perfect alignment)

**`feature_based_registration(img_src, img_ref)`** — Pipeline SIFT + FLANN + Lowe's ratio test (0.75) + RANSAC + warpPerspective. Returns aligned, H, waktu_ms.

**`cv2.warpAffine(img, warp_matrix, (w_ref, h_ref))`** — Warping untuk mode translation/Euclidean/affine (matriks 2×3).

**`cv2.warpPerspective(img, warp_matrix, (w_ref, h_ref), flags=INTER_LINEAR + WARP_INVERSE_MAP)`** — Warping untuk mode homography (matriks 3×3), menggunakan `WARP_INVERSE_MAP` karena warp_matrix dari ECC mengacu ke mapping inverse.

**Checkerboard Visualization**: `np.where((x+y)%2==0, img1[y,x], img2[y,x])` — Menampilkan pola papan catur untuk inspeksi alignment secara visual.

#### **Tiga Dataset Alignment**
- `alignment_original.jpg` — Gambar referensi
- `alignment_translated.jpg` — Versi yang telah ditranslasi
- `alignment_rotated.jpg` — Versi yang telah dirotasi
- `alignment_perspective.jpg` — Versi yang telah mengalami perspektif distortion

#### **Input Data**
- `alignment_original.jpg`, `alignment_translated.jpg`, `alignment_rotated.jpg`, `alignment_perspective.jpg`

#### **Output Hasil**
- `13_<mode>_registered.jpg` — Hasil registrasi per mode (translation, euclidean, affine, homography)
- `13_feature_based_result.jpg` — Hasil registrasi berbasis fitur
- `13_checkerboard_*.png` — Visualisasi overlay checkerboard per metode
- `13_alignment_error_map.png` — Peta error (selisih absolut) setelah alignment
- `13_quality_report.json` — Metrik: correlation coefficient, pixel error, waktu_ms
- `13_comparison_grid.png` — Grid perbandingan semua metode

#### **Langkah-Langkah Percobaan**
1. Memuat 4 gambar alignment (original, translated, rotated, perspective)
2. Feature-based registration: SIFT + FLANN + RANSAC pada setiap pasangan terhadap original
3. ECC registration untuk setiap mode transformasi (translation, euclidean, affine, homography)
4. Tentukan kriteria ECC: `maxCount=1000`, `epsilon=1e-6`
5. Inisialisasi warp_matrix: identity 2×3 (untuk non-homography) atau 3×3 (untuk homography)
6. Jalankan `cv2.findTransformECC()` untuk setiap mode
7. Visualisasi: checkerboard overlay sebelum dan sesudah registrasi
8. Hitung error map: `cv2.absdiff(original, registered)` → mean/std
9. Grid perbandingan: feature-based vs ECC (4 mode) + checkerboard visualization
---

---

### PRACTIKUM 14: LAPLACIAN PYRAMID BLENDING (DETAIL)

#### **Definisi**
Teknik blending multi-band menggunakan dekomposisi Laplacian pyramid untuk memproses frekuensi rendah (luminance global) dan frekuensi tinggi (detail lokal) secara terpisah pada setiap level piramida, menghasilkan transisi yang sangat halus di area overlap.

#### **Tujuan Penelitian**
- Menganalisis struktur Gaussian pyramid dan Laplacian pyramid
- Mengevaluasi kualitas blending pada berbagai level (LEVELS=3, 4, 5)
- Mengidentifikasi jumlah level optimal untuk keseimbangan kualitas vs komputasi
- Memahami rekonstruksi gambar dari Laplacian pyramid

#### **Struktur Piramida**
```
Gaussian Pyramid G:
  G[0] = img (full resolution)
  G[i+1] = pyrDown(G[i])    # Gaussian blur + downsample 2x

Laplacian Pyramid L:
  L[i] = G[i] - pyrUp(G[i+1])    untuk i = 0..n-2
  L[n-1] = G[n-1]                 # Low-frequency residual (level terakhir)

Rekonstruksi:
  G[i] = L[i] + pyrUp(G[i+1])
```

#### **Fungsi Utama**
**`build_gaussian_pyramid(img, levels)`** — Membangun Gaussian pyramid:
```python
pyramid = [img.copy()]
for i in range(1, levels):
    pyramid.append(cv2.pyrDown(pyramid[-1]))  # downsample 2x + Gaussian blur
```

**`build_laplacian_pyramid(gaussian_pyramid)`** — Membangun Laplacian pyramid:
```python
for i in range(levels - 1):
    upsampled = cv2.pyrUp(gaussian_pyramid[i + 1])
    upsampled = cv2.resize(upsampled, (w, h))  # fix ukuran
    lap = cv2.subtract(gaussian_pyramid[i], upsampled)
laplacian.append(gaussian_pyramid[-1])  # residual
```

**`reconstruct_from_laplacian(laplacian_pyramid)`** — Rekonstruksi:
```python
result = laplacian[-1]  # mulai dari level terendah
for i in range(levels - 2, -1, -1):
    result = cv2.pyrUp(result)
    if result.shape != laplacian[i].shape:
        result = cv2.resize(result, (laplacian[i].shape[1], laplacian[i].shape[0]))
    result = cv2.add(result, laplacian[i])
```

**Multi-band Blending**:
```python
# Untuk setiap level:
weight_l = build_gaussian_pyramid(mask_left, levels)
weight_r = build_gaussian_pyramid(mask_right, levels)
blend_l = [laplacian_l[i] * (weight_l[i] / (weight_l[i] + weight_r[i]))]
blend_r = [laplacian_r[i] * (weight_r[i] / (weight_l[i] + weight_r[i]))]
blended_level = cv2.add(blend_l, blend_r)
# Rekonstruksi dari blended_level
```

#### **Parameter Kunci**
- `LEVELS = 5` — Jumlah level piramida (default experiment)
- `divisor = 2 ** LEVELS` — Ukuran gambar harus kelipatan 2^LEVELS agar pyrDown/pyrUp konsisten
- `cv2.pyrDown()` — Gaussian blur + downsample (2x)
- `cv2.pyrUp()` — Upsample (2x) + Gaussian blur
- `cv2.subtract()` — Selisih untuk Laplacian (detail)
- `cv2.add()` — Rekonstruksi dari Laplacian

#### **Input Data**
- `pair_left.jpg`, `pair_right.jpg` — Gambar pasangan untuk demo blending

#### **Output Hasil**
- `14_pyramid_levels_visualization.png` — Visualisasi semua level Gaussian dan Laplacian
- `14_blend_single_level_{1..5}.png` — Blending dengan jumlah level berbeda
- `14_blend_comparison.png` — Grid perbandingan: no blend vs feather vs multi-band (1-5 levels)
- `14_reconstruction_test.png` — Verifikasi: original vs reconstructed (harus identik)
- `14_edge_comparison.png` — Magnitude gradient sebelum/sesudah blending
- `14_level_stats.json` — Statistik per level: mean, std, energy
- `14_spectrum_comparison.png` — Perbandingan frequency spectrum

#### **Langkah-Langkah Percobaan**
1. Implementasi `build_gaussian_pyramid()` dengan `cv2.pyrDown()`
2. Implementasi `build_laplacian_pyramid()` menggunakan `cv2.subtract(G[i], pyrUp(G[i+1]))`
3. Implementasi `reconstruct_from_laplacian()` menggunakan `cv2.add()` + `cv2.pyrUp()`
4. Verifikasi: reconstruct original dari Laplacian pyramid → harus identik
5. Bangun piramida untuk kedua gambar (pair_left, pair_right)
6. Buat mask Gaussian pyramid dari mask overlap (kiri vs kanan)
7. Blend per level: weighted average berdasarkan mask Gaussian
8. Rekonstruksi gambar hasil blending dari blended Laplacian pyramid
9. Uji berbagai LEVELS (3, 4, 5) dan visualisasi perbedaan kualitas
10. Analisis: mean, std, edge magnitude per level untuk kuantifikasi
---

---

### PRACTIKUM 15: GAIN COMPENSATION MANUAL

#### **Definisi**
Implementasi manual berbagai metode exposure/gain compensation untuk panorama yang terdiri dari gambar dengan exposure berbeda-beda. Perbedaan exposure menyebabkan seam brightness yang terlihat jelas; gan compensation menyeimbangkan intensitas antar gambar secara global atau lokal.

#### **Tujuan Penelitian**
- Menganalisis dampak exposure variation terhadap kualitas panorama
- Mengevaluasi 17+kombinasi metode kompensasi: global, per-channel, LAB, CLAHE, histogram matching
- Mengidentifikasi metode terbaik untuk skenario outdoor/indoor dalam praktikum
- Mengukur efektivitas melalui analisis histogram overlap area

#### **Fungsi Utama**
**`cv2.cvtColor(img, cv2.COLOR_BGR2HSV)` / `COLOR_BGR2LAB`** — Konversi ruang warna untuk analisis brightness terpisah dari chrominance:
- V-channel (HSV): brightness/value scalar
- L-channel (LAB): luminance

**`cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))`** — Contrast Limited Adaptive Histogram Equalization. Melakukan equalisasi histogram secara lokal per tile untuk menghindari over-amplification noise.

**`cv2.equalizeHist(gray)`** — Ekualisasi histogram global untuk seluruh gambar grayscale.

**CLAHE pada LAB**:
```python
lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
l, a, b = cv2.split(lab)
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
l_enhanced = clahe.apply(l)
lab_enhanced = cv2.merge([l_enhanced, a, b])
result = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
```

**Global Gain Compensation**:
```python
gain = mean_reference / mean_source
compensated = np.clip(img.astype(np.float64) * gain, 0, 255).astype(np.uint8)
```

**Block-Based Gain Compensation** (block_size=64):
```python
gain = ref_block_mean / src_block_mean
gain = np.clip(gain, 0.3, 3.0)  # clipping untuk mencegah ekstrem
result[y1:y2, x1:x2] = np.clip(region * gain, 0, 255)
```

#### **Parameter Eksperimen**
- `clipLimit=2.0, tileGridSize=(8,8)` — CLAHE default
- `block_size=64` — Ukuran blok untuk block-based gain
- `gain clipping: [0.3, 3.0]` — Batas gain ekstrem
- `ratio_thresh=0.75` — Lowe's ratio untuk homography
- `RANSAC, threshold=5.0` — Homography estimation

#### **Input Data**
- `exposure_dark_1.jpg`, `exposure_normal_2.jpg`, `exposure_bright_3.jpg` — Gambar dengan perbedaan exposure
- `panorama_outdoor_1..3.jpg` — Gambar outdoor normal untuk referensi

#### **Output Hasil**
- `15_compensated_global.jpg`, `15_compensated_lab.jpg`, `15_compensated_clahe.jpg` — Per metode global
- `15_stitched_global.jpg`, `15_stitched_lab.jpg`, `15_stitched_clahe.jpg`, `15_stitched_block.jpg` — Stitching per metode
- `15_stitcher_auto.jpg` — Baseline OpenCV Stitcher
- `15_stitched_with_gain.jpg` — Stitching dengan gain compensation terbaik
- `15_histogram_original_vs_compensated.png` — Perbandingan histogram vertikal
- `15_overlap_analysis.png` — Analisis overlap area dengan mask overlay
- `15_gain_comparison.png` — Perbandingan gain factors antar metode dalam grid
- `15_method_comparison.json` — Kualitas metrik per metode
- `15_final_stitched_with_compensation.jpg` — Hasil akhir panorama
- `15_entropy_comparison.png` — Entropy per metode sebagai metrik kualitas

#### **Langkah-Langkah Percobaan**
1. Memuat gambar exposure (dark, normal, bright) + outdoor normal
2. Analisis brightness: mean, std, histogram untuk setiap gambar
3. Implementasi 17+ kombinasi kompensasi
4. Global gain, per-channel gain, LAB luminance adjustment
5. CLAHE pada L-channel LAB
6. Histogram equalization global pada setiap channel
7. Block-based gain (64×64) untuk koreksi lokal
8. Kombinasi: CLAHE + gain compensation
9. Stitching dengan setiap metode kompensasi
10. Analisis overlap area: mean diff, std diff, entropy
11. Grid perbandingan: original vs semua metode vs stitcher auto
12. Evaluasi kualitas final: entropy, brightness consistency, seam visibility
---

---

### PRACTIKUM 16: EVALUASI KUALITAS STITCHING (PSNR, SSIM)

#### **Definisi**
Penggunaan metrik kuantitatif PSNR, SSIM, dan analisis area overlap untuk mengevaluasi kualitas hasil stitching secara objektif. Membandingkan 3 metode blending: no-blend, feather, dan multi-band (Laplacian pyramid).

#### **Tujuan Penelitian**
- Mengukur kualitas stitching dengan metrik standar (PSNR, SSIM)
- Menganalisis distribusi error pada area overlap dan seam
- Mengevaluasi korelasi antar metrik (PSNR vs SSIM vs edge alignment)
- Menetapkan ambang batas kualitas yang diterima per metode blending

#### **Fungsi dan Metode Utama**
- **Manual PSNR**: `10 * np.log10(255**2 / MSE)` — Peak Signal-to-Noise Ratio dalam dB. MSE = `np.mean((I1 - I2)**2)`.
- **Manual SSIM**: `[(2μxμy+C1)(2σxy+C2)] / [(μx²+μy²+C1)(σx²+σy²+C2)]` dengan C1=0.01², C2=0.03² (gaussian blur untuk estimasi lokal).
- **`cv2.PSNR(img1, img2)`** — PSNR resmi OpenCV.
- **`cv2.matchTemplate(I, T, cv2.TM_CCOEFF_NORMED)`** — Template matching untuk evaluasi alignment.
- **Edge Alignment Error**: `cv2.Canny(img, 100, 200)` → hitung displacement tepi di area seam.
- **`cv2.absdiff(I1, I2)`** — Perbedaan absolut per piksel untuk difference map.

#### **Interpretasi Kualitas**

| Metrik | Range | Kualitas |
|--------|-------|----------|
| PSNR | > 40 dB | Sangat Baik |
| PSNR | 30–40 dB | Baik |
| PSNR | 20–30 dB | Cukup |
| PSNR | < 20 dB | Buruk |
| SSIM | 0.90–1.00 | Sangat Baik |
| SSIM | 0.70–0.89 | Baik |
| SSIM | 0.50–0.69 | Cukup |
| SSIM | < 0.50 | Buruk |

#### **Metode Blending yang Dievaluasi**
1. **No Blend** — Overwrite langsung, cepat tapi seam tajam
2. **Feather Blend** — `cv2.distanceTransform(mask, cv2.DIST_L2, 5)` untuk weight gradient
3. **Multi-band (Laplacian Pyramid)** — Blending per level frekuensi

#### **Input Data**
- `pair_left.jpg`, `pair_right.jpg` — Gambar pasangan stitching

#### **Output Hasil**
- `16_no_blend.jpg`, `16_feather_blend.jpg`, `16_multiband_blend.jpg` — Hasil stitching per metode
- `16_difference_map_no_blend.png`, `16_difference_map_feather.png`, `16_difference_map_multiband.png` — Heatmap perbedaan
- `16_quality_report.json` — PSNR, SSIM, mean error, std error per metode
- `16_quality_summary.csv` — Tabel ringkasan semua metrik
- `16_ssim_maps.png` — Visualisasi SSIM lokal per metode
- `16_blending_comparison.png` — Grid 1×3 perbandingan visual
- `16_quality_metrics_plot.png` — Grafik bar chart perbandingan metrik

#### **Langkah-Langkah Percobaan**
1. Memuat pair images, hitung homography dengan SIFT + FLANN + RANSAC
2. Stitching dengan no blend, feather blend, multi-band blend
3. Crop black borders dari semua hasil
4. Untuk area overlap: hitung PSNR manual + OpenCV PSNR
5. Hitung SSIM manual (gaussian blur untuk komponen μ, σ local)
6. Hitung difference map: `cv2.absdiff()` + `cv2.normalize()` + `cv2.applyColorMap()` → heatmap
7. Edge alignment: `cv2.Canny()` pada kedua gambar → selisih posisi tepi
8. Simpan JSON report + CSV summary + visualisasi heatmap + plot metrics

---

### PRACTIKUM 17: PANORAMA LOOP CLOSURE

#### **Definisi**
Teknik penyelesaian loop closure untuk panorama 360° dimana gambar pertama dan terakhir saling overlap. Tanpa loop closure, akumulasi error dari chain homography menyebabkan drift/misalignment saat loop kembali. Program ini mendeteksi loop, menghitung residual error, dan mendistribusikan koreksi secara merata.

#### **Tujuan Penelitian**
- Menganalisis error akumulatif dalam chain homography
- Mengevaluasi efektivitas koreksi loop closure
- Memastikan kontinuitas geometris di area loop (gambar 7 ↔ gambar 1)
- Membandingkan panorama tanpa vs dengan loop correction

#### **Algoritma Loop Closure**
1. Compute pairwise homography: H_pairs[i] = gambar i → i+1 (untuk i=1..6)
2. Loop detection: H_loop = gambar 7 → gambar 1 (matching first & last)
3. Loop detected jika `n_inlier_loop >= 10`
4. Chain homography tanpa closure: `H_cum[i] = H_cum[i+1] @ H_pairs[i]` (kiri) atau `H_cum[i] = H_cum[i-1] @ inv(H_pairs[i-1])` (kanan), referensi = gambar tengah
5. Residual error: `H_error = H_cum_no_closure[-1] @ inv(H_loop)` → bedakan dari identity
6. Distribusi koreksi: `ΔH_i = interpolate(H_identity, H_error, |i-ref_idx|/max_dist)` untuk setiap gambar
7. Terapkan koreksi ke homographies sebelum warping
8. Warp + distance-based weighted blending + stitch

#### **Fungsi Utama**
**`deteksi_dan_match(img1, img2)`** — SIFT (nfeatures=2000) + FLANN (KD-tree, trees=5, checks=100) + Lowe's ratio (0.75).
**`hitung_homography(img1, img2)`** — Returns H (3×3), n_inlier, n_match.
**`cv2.drawMatches()`** — Visualisasi loop detection (50 matches).
**`cv2.addWeighted(img1, 0.5, img2, 0.5, 0)`** — Blending di area loop overlap.

#### ** Strategi Koreksi Error**
```
Gambar referensi: tengah (ref_idx = n // 2)
H_target = n_inlier_loop >= 10 ? H_loop : H_cum_no_closure[-1]
Error per image = interpolate(H_identity → H_target, fraction dari distance to reference)
```

#### **Input Data**
- `panorama_loop_1.jpg` sampai `panorama_loop_7.jpg` — 7 gambar loop panorama

#### **Output Hasil**
- `17_input_images.png` — Grid input 7 gambar
- `17_loop_detection_matches.jpg` — Visualisasi matches gambar 7 ↔ 1
- `17_loop_detection_vis.png` — Diagram loop detection
- `17_accumulated_error.png` — Plot error kumulatif sebelum koreksi
- `17_correction_values.png` — Nilai koreksi per gambar
- `17_pano_tanpa_closure.jpg` — Panorama tanpa loop correction
- `17_pano_dengan_closure.jpg` — Panorama dengan loop correction
- `17_perbandingan_closure.png` — Side-by-side tanpa vs dengan closure
- `17_zoom_loop_area.png` — Zoom area dimana gambar 7 dan 1 bertemu
- `17_error_comparison.png` — Grafik error per gambar (sebelum vs sesudah)
- `17_pipeline_komprehensif.png` — Full pipeline figure dengan annotation
- `17_match_statistics.txt` — Tabel matches + inliers per pasangan

#### **Langkah-Langkah Percobaan**
1. Memuat 7 gambar loop panorama (panorama_loop_1..7.jpg)
2. Tampilkan grid input images
3. Hitung pairwise homography untuk pasangan 1→2, 2→3, ..., 6→7
4. Loop detection: match gambar 7 ↔ gambar 1, hitung H_loop + inlier count
5. Visualisasi loop matches (drawMatches + matplotlib)
6. Tentukan `loop_detected = (n_inlier_loop >= 10)`
7. Bangun chain homography tanpa closure (referensi = tengah)
8. Warp + distance-based weighted blending (tanpa closure)
9. Hitung residual error: `H_error = H_cum[-1] * inv(H_loop)`
10. Distribusikan koreksi secara linear berdasarkan jarak ke referensi
11. Terapkan koreksi ke semua homographies → `H_cum_with_closure`
12. Warp + blend dengan corrected homographies
13. Zoom area loop (where image 7 meets image 1) untuk detail comparison
14. Grid perbandingan + grafik error per image + statistics table

---

### PRACTIKUM 18: DOCUMENT STITCHING

#### **Definisi**
Implementasi teknik penyatuan dokumen scan/halaman buku dengan fokus pada preservasi teks dan konten informasi. Document stitching berbeda dari panorama biasa karena dokumen memiliki bentuk persegi panjang yang jelas, butuh koreksi perspektif sebelum digabungkan, dan fokus pada keterbacaan teks.

#### **Tujuan Penelitian**
- Menganalisis perbedaan document stitching vs panorama stitching
- Mengevaluasi efektivitas perspective correction (4-point → rectangle)
- Mengoptimalkan proses untuk kualitas bacaan teks
- Membandingkan 3 metode enhancement (binary, adaptive, CLAHE)

#### **Pipeline Khusus**
1. **Document Detection**: Grayscale → GaussianBlur(5×5,0) → Canny(50,200) → dilate → findContours → approxPolyDP(epsilon=0.02×perimeter) → 4-corner detection
2. **Perspective Correction**: `cv2.getPerspectiveTransform(ordered_corners, dst_rect)` + `cv2.warpPerspective()` → document rectified ke rectangle sempurna
3. **Alignment (3 Metode)**:
   - **Vertical Stack** (`np.vstack`) — langsung gabung vertikal
   - **Feature-based**: SIFT + FLANN + RANSAC + feather blend
   - **Template Matching**: `cv2.matchTemplate(TM_CCOEFF_NORMED)` dengan `overlap_height=60` + feather blend
4. **Enhancement (3 Metode)**:
   - **Binary**: Otsu threshold `cv2.threshold(gray, 0, 255, THRESH_BINARY + THRESH_OTSU)`
   - **Adaptive**: `cv2.adaptiveThreshold(gray, 255, ADAPTIVE_THRESH_GAUSSIAN_C, THRESH_BINARY, 15, 10)`
   - **CLAHE**: `cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))`

#### **Fungsi Utama**

| Fungsi | Tujuan |
|--------|--------|
| `deteksi_sudut_dokumen(image)` | Grayscale → GaussianBlur(5×5) → Canny(50,200) → dilate → findContours(RETR_EXTERNAL) → sort by area → approxPolyDP(0.02×perimeter). Returns 4 corners atau bounding box fallback. |
| `urutkan_sudut(pts)` | Urutkan 4 titik: TL (sum min), BR (sum max), TR (diff min), BL (diff max) |
| `koreksi_perspektif(image, corners)` | Orders corners → hitung target width/height dari Euclidean distance sudut → `getPerspectiveTransform()` → `warpPerspective()` |
| `enhance_dokumen(image, method)` | Binary(Otsu) / Adaptive(blockSize=15, C=10) / CLAHE(clipLimit=2.0, 8×8) |
| `stitch_dokumen_feature(img1, img2)` | SIFT + FLANN + RANSAC + warp + feather blend |
| `stitch_dokumen_template(img1, img2, overlap_height=60)` | Cari template match terbaik (TM_CCOEFF_NORMED) untuk alignment vertikal + feather blend |

#### **Input Data**
- `dokumen_1.jpg`, `dokumen_2.jpg`, `dokumen_3.jpg` — Dokumen scan

#### **Output Hasil**
- `18_vstack.jpg`, `18_hstack.jpg` — Basic stacking
- `18_feature_stitch_12.jpg`, `18_feature_stitch_all.jpg` — Feature-based stitch
- `18_template_stitch_12.jpg`, `18_template_stitch_all.jpg` — Template matching stitch
- `18_enhanced_binary.jpg`, `18_enhanced_adaptive.jpg`, `18_enhanced_clahe.jpg` — Per metode enhancement
- `18_enhancement_comparison.png` — Grid perbandingan enhancement
- `18_whiteboard_variasi.png`, `18_whiteboard_koreksi.png` — Whiteboard simulation (rotate + warp)
- `18_perbandingan_3_metode.png` — Grid vstack vs feature vs template
- `18_pipeline_lengkap.png` — Full pipeline figure

#### **Langkah-Langkah Percobaan**
1. Memuat 3 dokumen (dokumen_1..3.jpg)
2. Deteksi 4 sudut untuk setiap dokumen → `deteksi_sudut_dokumen()`
3. Koreksi perspektif → `koreksi_perspektif()` untuk setiap dokumen
4. Resize corrected docs ke uniform width
5. **Vertical stack**: `np.vstack([doc1, doc2, doc3])`
6. **Feature-based alignment**: SIFT + FLANN + RANSAC → warp doc2→doc1 → feather blend → doc3→result
7. **Template matching**: Panorama → `cv2.matchTemplate(TM_CCOEFF_NORMED)` → fine align vertikal (overlap_height=60) → feather blend
8. Enhancement 3 jenis pada vertical stack hasil
9. Whiteboard simulation: rotate doc1 (+2°), rotate doc2 (-3°), perspective warp doc1 → correction each
10. Grid perbandingan + full pipeline visualization

---

### PRACTIKUM 19: PANORAMA PIPELINE LENGKAP

#### **Definisi**
Integrasi seluruh komponen yang telah dipelajari menjadi satu pipeline panorama profesional dengan arsitektur class-based yang modular: `detect_features → match_features → estimate_homographies → compute_canvas_size → warp_images → exposure_compensate → find_seam → blend_multiband → crop_result`. Setiap tahap mencatat waktu eksekusi untuk profiling.

#### **Tujuan Penelitian**
- Menganalisis desain pipeline yang scalable dan modular
- Mengevaluasi performance profiling per tahap (timing breakdown)
- Membandingkan hasil dengan OpenCV Stitcher API secara kuantitatif
- Mengidentifikasi bottleneck dan optimalisasi per tahap

#### **Class: PanoramaPipeline**
```python
class PanoramaPipeline:
    def __init__(self, n_features=2000, ratio_thresh=0.75, 
                 ransac_thresh=5.0, blend_levels=4):
        # Konfigurasi
        self.n_features = n_features      # SIFT max features
        self.ratio_thresh = ratio_thresh  # Lowe's ratio (default 0.75)
        self.ransac_thresh = ransac_thresh  # RANSAC pixel threshold
        self.blend_levels = blend_levels  # Laplacian pyramid levels
        
        # Intermediate containers
        self.images = []
        self.keypoints = []
        self.descriptors = []
        self.pair_matches = []       # {'good', 'H', 'inliers'}
        self.homographies = []       # Kumulatif ke referensi
        self.canvas_size = (0, 0)    # (w, h)
        self.translation = None      # Matriks translasi canvas
        self.warped_images = []
        self.warped_masks = []
        self.compensated = []        # Setelah exposure comp.
        self.seam_masks = []
        self.blended = None
        self.cropped = None
        self.timings = {}            # Profiling per tahap
        self.stats = {}              # Statistik agregat
```

#### **9 Tahap Pipeline**

| Tahap | Metode | Output |
|-------|--------|--------|
| 1. `detect_features()` | `cv2.SIFT_create(nfeatures=2000)` | keypoints, descriptors per gambar |
| 2. `match_features()` | FLANN (KD-tree, trees=5, checks=100) + Lowe ratio + RANSAC(5.0) | `pair_matches[i] = {'good', 'H', 'inliers'}` |
| 3. `estimate_homographies()` | Chain multiplication: gambar tengah = reference | `homographies[i]` kumulatif ke referensi |
| 4. `compute_canvas_size()` | perspectiveTransform semua sudut → bounding box | `canvas_size = (w, h)`, `translation` matrix |
| 5. `warp_images()` | `warpPerspective(img, T @ H, (w, h))` | `warped_images`, `warped_masks` |
| 6. `exposure_compensate()` | LAB conversion → rata-rata L-channel per gambar → gain normalization + `cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))` | `compensated[]` |
| 7. `find_seam()` | `absdiff` overlap → distance transform → max-distance path | `seam_masks[]` |
| 8. `blend_multiband()` | Gaussian pyramid weight + Laplacian pyramid blend per level + rekonstruksi | `blended` (final panorama) |
| 9. `crop_result()` | `threshold(gray, 5)` → `findContours(RETR_EXTERNAL)` → `boundingRect(largest) + 5px margin` | `cropped` |

#### **Chain Homography Logic**
```python
# Referensi = gambar tengah
ref_idx = n // 2
H_cum[ref_idx] = I

# Chain ke kiri
for i in range(ref_idx-1, -1, -1):
    H_pair = pair_matches[i]['H']
    H_cum[i] = H_cum[i+1] @ H_pair

# Chain ke kanan
for i in range(ref_idx+1, n):
    H_pair = pair_matches[i-1]['H']
    H_inv = np.linalg.inv(H_pair) if np.linalg.det(H_pair) != 0 else I
    H_cum[i] = H_cum[i-1] @ H_inv
```

#### **Multi-band Blending Detail**
```python
# Build Gaussian pyramid weight maps
weight_l = build_gaussian_pyramid(mask_left, levels)
weight_r = build_gaussian_pyramid(mask_right, levels)

# Per level:
blend_lvl = (img_lap_l[i] * (weight_l[i] / (weight_l[i] + weight_r[i])) +
             img_lap_r[i] * (weight_r[i] / (weight_l[i] + weight_r[i])))

# Reconstruct from blended Laplacian pyramid
```

#### **Input Data**
- `panorama_outdoor_1.jpg` sampai `panorama_outdoor_3.jpg`
- `panorama_wide_1.jpg` sampai `panorama_wide_5.jpg`
- `panorama_indoor_1.jpg` sampai `panorama_indoor_4.jpg`

#### **Output Hasil**
- `19_pipeline_<safe_name>.jpg` — Hasil panorama per dataset (mis: `19_pipeline_outdoor_3_gambar.jpg`)
- `19_stages_<safe_name>.png` — Visualisasi setiap tahap pipeline
- `19_cv_stitcher_<safe_name>.jpg` — Baseline OpenCV Stitcher untuk perbandingan
- `19_pipeline_vs_stitcher.png` — Side-by-side pipeline vs Stitcher API
- `19_profiling_timing.png` — Grafik breakdown waktu per tahap
- `19_pipeline_flow.png` — Diagram alur pipeline dengan timing annotation
- `19_stats_summary.json` — Statistik lengkap: keypoints, matches, inliers, timing, ukuran

#### **Langkah-Langkah Percobaan**
1. Inisialisasi `PanoramaPipeline(n_features=2000, ratio_thresh=0.75, ransac_thresh=5.0, blend_levels=4)`
2. Load images → `pipeline.images = [...]`
3. Tahap 1: `detect_features()` — SIFT detectAndCompute, count total keypoints
4. Tahap 2: `match_features()` — FLANN matching, ratio test, RANSAC homography per pair
5. Tahap 3: `estimate_homographies()` — Chain multiplication from middle reference
6. Tahap 4: `compute_canvas_size()` — Transform corners → bounding box → `canvas_size + translation matrix`
7. Tahap 5: `warp_images()` — `warpPerspective(T @ H, canvas_size)` untuk setiap gambar
8. Tahap 6: `exposure_compensate()` — LAB L-channel → gain normalization → CLAHE
9. Tahap 7: `find_seam()` — absdiff overlap → distance transform → optimal seam path
10. Tahap 8: `blend_multiband()` — Gaussian weight pyramid + Laplacian image pyramid blend + reconstruct
11. Tahap 9: `crop_result()` — threshold(5) → findContours → boundingRect + 5px margin
12. Profiling: catat `self.timings['detect'], ['match'], ['homography'], ['canvas'], ['warp'], ['exposure'], ['seam'], ['blend'], ['crop']`
13. Perbandingan: jalankan `cv2.Stitcher_create(PANORAMA)` pada dataset yang sama
14. Grid perbandingan: pipeline vs stitcher + timing bar chart + flow diagram

---

### PRACTIKUM 20: PROYEK - APLIKASI PANORAMA MAKER

#### **Definisi**
Pengembangan aplikasi panorama maker lengkap (class-based) yang mengintegrasikan seluruh konsep menjadi aplikasi nyata dengan 3 mode operasi: Auto (OpenCV Stitcher), Manual (full pipeline dengan konfigurasi penuh), dan Fast (ORB + feather blend). Aplikasi ini menjalankan batch processing pada multiple image sets dan menghasilkan quality report, timing comparison, dan gallery.

#### **Tujuan Penelitian**
- Mengintegrasikan seluruh konsep menjadi aplikasi nyata yang tersaji rapi
- Menganalisis performance comparison antar mode (Auto vs Manual vs Fast)
- Menyediakan rekomendasi mode: Manual (≤3 gambar), Auto (3–5 gambar), Fast (>5 gambar)
- Mengukur kualitas dan kecepatan per mode per image set

#### **Class: PanoramaMaker**
```python
class PanoramaMaker:
    def __init__(self, config=None):
        # Default config
        default_config = {
            'detector': 'sift',        # 'sift' atau 'orb'
            'n_features': 2000,        # Jumlah fitur maksimum
            'ratio_thresh': 0.75,      # Lowe's ratio threshold
            'blend_method': 'multiband', # 'none', 'feather', 'multiband'
            'blend_levels': 4,         # Level Laplacian pyramid (multiband)
            'ransac_thresh': 5.0,      # RANSAC pixel threshold
        }
        self.config = default_config
        if config:
            self.config.update(config)
        self.results = {}
        self.all_timings = {}
        self.all_stats = {}
    
    def _create_detector(self):
        # SIFT: cv2.SIFT_create(nfeatures=self.config['n_features'])
        # ORB:  cv2.ORB_create(nfeatures=self.config['n_features'])
    
    def _create_matcher(self):
        # SIFT: cv2.FlannBasedMatcher(FLANN_INDEX_KDTREE=1, trees=5, checks=100)
        # ORB:  cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)
    
    def _detect_and_match(self, img1, img2):
        # Detect + knn(k=2) + ratio test + findHomography(RANSAC)
        # Returns: H (3×3), n_match, n_inlier
    
    def stitch_auto(self, images, label=""):
        # cv2.Stitcher_create(cv2.Stitcher_PANORAMA)
        # stitcher.stitch(images) → returns (result, elapsed) atau (None, elapsed)
    
    def stitch_manual(self, images, label=""):
        # Full pipeline: detect + match + estimate H (chain from middle)
        # + compute canvas + warp + exposure comp + seam find + blend + crop
        # Returns: (result, elapsed)
    
    def stitch_fast(self, images, label=""):
        # Temporarily switch config: detector='orb', blend_method='feather', n_features=1000
        # Then call stitch_manual()
        # Restore config after
        # Returns: (result, elapsed)
    
    def process_set(self, images, set_name):
        # Run all 3 modes: auto, manual, fast
        # Return dict: {'Auto': (result, elapsed), 'Manual': ..., 'Fast': ...}
    
    def generate_quality_report(self, set_name, reference_image=None):
        # Per mode: width, height, total_pixels, time
        # mean_brightness, std_brightness, min_val, max_val
        # entropy = -∑ p * log2(p) from histogram
        # Return: stats dict
```

#### **Tiga Mode Operasi**

| Mode | Detector | Matcher | Blending | Karakteristik | Waktu Relatif |
|------|----------|---------|----------|---------------|---------------|
| **Auto** | Built-in | Built-in | Built-in | Paling mudah, BA + exp. comp. built-in | 1.0x |
| **Manual** | SIFT (nfeatures=2000) | FLANN (trees=5, checks=100) | Multiband (levels=4) / Feather | Kontrol penuh, kualitas terbaik | ~3–5x |
| **Fast** | ORB (nfeatures=1000) | BFMatcher (Hamming) | Feather (distanceTransform) | Real-time, cepat | ~0.2x |

#### **Auto-Crop Implementation**
```python
def _auto_crop(self, result):
    # Konversi ke grayscale
    gray = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
    # Binary threshold untuk area valid (T=5)
    _, thresh = cv2.threshold(gray, 5, 255, cv2.THRESH_BINARY)
    # Find contours area terluar
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        largest = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(largest)
        # Tambah margin 5px
        x = max(x-5, 0); y = max(y-5, 0)
        w = min(w+10, result.shape[1]-x)
        h = min(h+10, result.shape[0]-y)
        return result[y:y+h, x:x+w]
    return result
```

#### **Blending Methods**
```python
def _blend_none(self, warped_list, mask_list):
    # Overwrite: canvas[mask] = warped[mask]
    # Cepat tapi seam tajam

def _blend_feather(self, warped_list, mask_list):
    # Distance transform per image sebagai weight
    # dist = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    # weight = dist / (dist.sum(axis=0) + epsilon)
    # result = Σ(warped * weight) / Σ(weight)

def _blend_multiband(self, warped_list, mask_list):
    # Build Gaussian pyramid of weight maps
    # Build Laplacian pyramid of warped images
    # Blend per level: img_lap[i] * weight_normalized
    # Reconstruct from blended Laplacian pyramid
```

#### **Input Data** (4 Image Sets)
- `panorama_outdoor_1.jpg` … `panorama_outdoor_3.jpg` — 3 gambar outdoor
- `panorama_indoor_1.jpg` … `panorama_indoor_4.jpg` — 4 gambar indoor
- `panorama_wide_1.jpg` … `panorama_wide_5.jpg` — 5 gambar wide panorama
- `dokumen_1.jpg`, `dokumen_2.jpg`, `dokumen_3.jpg` — 3 dokumen untuk document mode

#### **Output Hasil**
- `20_<safe_set>_auto.jpg`, `20_<safe_set>_manual.jpg`, `20_<safe_set>_fast.jpg` — Per set × per mode
- `20_timing_comparison.png` — Bar chart: waktu per mode per image set
- `20_comparison_<safe_set>.png` — Grid perbandingan 3 mode per set
- `20_gallery_panorama.png` — Gallery semua panorama dalam satu grid
- `20_comprehensive_summary.png` — 6-panel figure: timing, size, quality per mode
- `20_quality_metrics.json` — Full quality report per set×mode

#### **Langkah-Langkah Percobaan**
1. Inisialisasi `PanoramaMaker(config={'detector':'sift', 'blend_method':'multiband', 'blend_levels':4})`
2. Load 4 image sets (outdoor 3, indoor 4, wide 5, dokumen 3)
3. Untuk setiap set: `process_set(images, set_name)` → Auto/Manual/Fast
4. Simpan hasil: `20_<set>_<mode>.jpg`
5. Compute quality metrics: width, height, pixels, time, brightness, entropy
6. Print table: Set | Mode | Status | Size | Time | Brightness | Entropy
7. Generate `20_timing_comparison.png` (bar chart)
8. Generate `20_comparison_<set>.png` per set (3-panel grid)
9. Generate `20_gallery_panorama.png` (grid semua hasil)
10. Generate `20_comprehensive_summary.png` (6-panel: timing + quality + size)
11. Mode recommendation: Manual ≤3 imgs, Auto 3–5, Fast >5

---

## Implementasi dan Struktur Direktori

### Struktur Direktori
```
Modul06 - Image Stitching dan Alignment/
├── praktikum/
│   ├── image/                    # Citra input (RGB, 640×480)
│   │   ├── pair_left.jpg         # Gambar kiri (pasangan stitching)
│   │   ├── pair_right.jpg        # Gambar kanan (pasangan stitching)
│   │   ├── grid_test.jpg         # Grid test untuk visualisasi distorsi
│   │   ├── panorama_outdoor_{1-3}.jpg   # Dataset panorama outdoor
│   │   ├── panorama_indoor_{1-4}.jpg    # Dataset panorama indoor
│   │   ├── panorama_wide_{1-5}.jpg      # Dataset panorama wide
│   │   ├── panorama_loop_{1-7}.jpg      # Dataset loop 360°
│   │   ├── exposure_{dark,normal,bright}_{1-3}.jpg  # Dataset exposure variation
│   │   └── dokumen_{1-3}.jpg    # Dataset document stitching
│   ├── output/                   # Hasil proses (JPEG/PNG/JSON/CSV)
│   ├── 01_stitching_manual_pipeline.py
│   ├── 02_opencv_stitcher_api.py
│   ├── 03_teknik_blending_perbandingan.py
│   ├── 04_multi_image_panorama.py
│   ├── 05_cylindrical_projection.py
│   ├── 06_spherical_projection.py
│   ├── 07_bundle_adjustment_konsep.py
│   ├── 08_exposure_compensation.py
│   ├── 09_seam_finding.py
│   ├── 10_realtime_interactive_stitching.py
│   ├── 11_panorama_cropping_auto.py
│   ├── 12_homography_estimation_visualisasi.py
│   ├── 13_image_registration.py
│   ├── 14_laplacian_pyramid_blending_detail.py
│   ├── 15_gain_compensation_manual.py
│   ├── 16_seam_quality_evaluation.py
│   ├── 17_panorama_loop_closure.py
│   ├── 18_document_stitching.py
│   ├── 19_panorama_pipeline_lengkap.py
│   ├── 20_proyek_panorama_app.py
│   └── download_image.py         # Script unduh citra dari internet
├── README.md                    # Dokumentasi ini
└── download_image.py            # Script unduh citra
```

### Format Output
- **Gambar**: JPEG (kualitas 95%, cv2.IMWRITE_JPEG_QUALITY=95)
- **Visualisasi**: PNG untuk grafik kompleks (matplotlib, DPI=150)
- **Data numerik**: JSON untuk metrik, CSV untuk tabel measurement
- **Ukuran canvas**: Dibatasi max 8000×4000 (praktikum 7), 6000×3000 (praktikum 8), 5000×3000 (praktikum 9, 13)

---

## Kesimpulan

Modul ini telah menyediakan implementasi lengkap untuk:

1. **Image Stitching Dasar** - Pipeline manual dan API
2. **Teknik Lanjutan** - Projection, blending, registration
3. **Optimisasi** - Real-time, loop closure, cropping
4. **Aplikasi Profesional** - Aplikasi siap pakai

**Key Findings:**
- Multi-band blending memberikan kualitas terbaik untuk area yang kompleks
- ORB memberikan speedup 10x dibandingkan SIFT untuk real-time
- Bundle adjustment dapat mengurangi error akumulatif hingga 80%
- LAB compensation lebih efektif daripada global gain untuk variasi exposure

---

## Referensi

1. Brown, M., & Lowe, D. G. (2007). *Automatic panoramic stitching from local affine-invariant features*. ICCV.
2. Haber, N., & Seitz, S. M. (2011). *Multi-view photo trimming*. ACM TOG.
3. Zhang, Z. (2000). *Parameter estimation techniques: A tutorial*. Image and Vision Computing.
4. OpenCV Documentation. *Stitching module*. https://docs.opencv.org/4.x/d9/d1c/group__stitching.html