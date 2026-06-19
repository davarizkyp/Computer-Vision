"""
Custom Input Example

Contoh ini menunjukkan bagaimana membuat program yang bisa menerima nama
file input gambar dari command line.

Gunakan program ini sebagai referensi ketika Anda ingin mengubah gambar
input pada skrip lain di modul 05.
"""

import argparse
import os
import cv2


def parse_args():
    parser = argparse.ArgumentParser(
        description="Contoh program yang menerima input gambar dari command line"
    )
    parser.add_argument(
        "--input",
        type=str,
        default="image/lena.jpg",
        help="Path ke gambar input. Bisa file lokal atau folder image/"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output/custom_input_example.png",
        help="Path file output untuk menyimpan hasil"
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Tampilkan hasil di jendela OpenCV"
    )
    return parser.parse_args()


def ensure_output_folder(output_path):
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def main():
    args = parse_args()

    input_path = args.input
    output_path = args.output

    if not os.path.isabs(input_path):
        input_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), input_path)

    if not os.path.isfile(input_path):
        print(f"[ERROR] Gambar input tidak ditemukan: {input_path}")
        print("Pastikan file ada atau gunakan --input dengan path yang benar.")
        return

    img = cv2.imread(input_path)
    if img is None:
        print(f"[ERROR] Gagal membaca gambar: {input_path}")
        return

    # Contoh pengolahan sederhana: konversi ke grayscale dan edge detection
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    # Gabungkan image asli dan hasil edge dalam satu gambar untuk output
    edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    combined = cv2.hconcat([img, edges_bgr])

    ensure_output_folder(output_path)
    cv2.imwrite(output_path, combined)
    print(f"Hasil tersimpan di: {output_path}")

    if args.show:
        cv2.imshow("Input + Edge", combined)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
