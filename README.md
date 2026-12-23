# ∫ Aplikasi Penyelesaian Integral Numerik

## 1. Deskripsi
Aplikasi Penyelesaian Integral Numerik merupakan aplikasi berbasis web yang dibuat menggunakan bahasa pemrograman Python dan framework Streamlit. Aplikasi ini digunakan untuk menghitung nilai integral tentu menggunakan beberapa metode numerik.

Pengguna dapat memasukkan fungsi matematika, menentukan batas bawah dan batas atas integral, mengatur jumlah partisi, serta memilih metode perhitungan yang diinginkan.

## 2. Tujuan
Tujuan pembuatan aplikasi ini adalah:
- Menerapkan konsep komputasi numerik dalam penyelesaian integral tentu.
- Memahami penerapan metode Trapesium dan metode Simpson.
- Membandingkan hasil perhitungan numerik dengan integral eksak.
- Mengembangkan aplikasi perhitungan matematika berbasis web.

## 3. Metode Perhitungan

Aplikasi ini menyediakan tiga metode integrasi numerik:

1. **Metode Trapesium**  
   Menghitung pendekatan luas daerah integral dengan membagi daerah menjadi beberapa bentuk trapesium.

2. **Metode Simpson 1/3**  
   Menggunakan pendekatan polinom kuadrat untuk menghitung nilai integral. Jumlah partisi harus genap.

3. **Metode Simpson 3/8**  
   Menggunakan pendekatan polinom kubik untuk menghitung nilai integral. Jumlah partisi harus merupakan kelipatan tiga.

## 4. Fitur Aplikasi

- Input fungsi matematika f(x).
- Input batas bawah dan batas atas integral.
- Input jumlah partisi.
- Pemilihan metode integrasi numerik.
- Validasi input dan jumlah partisi.
- Menampilkan hasil perhitungan integral numerik.
- Menampilkan penjelasan rumus metode yang dipilih.
- Menampilkan tabel titik partisi dan nilai fungsi.
- Menampilkan grafik fungsi dan daerah integral.
- Membandingkan hasil numerik dengan integral eksak jika dapat dihitung.
- Menampilkan galat absolut.
- Menampilkan kesimpulan hasil perhitungan.

## 5. Teknologi dan Library

Aplikasi ini dikembangkan menggunakan:

- Python
- Streamlit
- NumPy
- SymPy
- Matplotlib
- Pandas

## 6. Cara Menjalankan Aplikasi

Pastikan Python sudah terinstal pada komputer.

**Langkah 1.** Unduh atau clone repository GitHub.

**Langkah 2.** Buka terminal pada folder proyek.

**Langkah 3.** Instal seluruh library yang diperlukan dengan perintah:

```bash
pip install -r requirements.txt
```

**Langkah 4.** Jalankan aplikasi menggunakan perintah:

```bash
streamlit run app.py
```

## 7. Contoh Pengujian

Contoh fungsi yang digunakan:

- Fungsi: x**2
- Batas bawah: 0
- Batas atas: 1

Hasil pengujian:

| Metode | Jumlah Partisi | Hasil |
|---|---:|---:|
| Trapesium | 10 | 0.3350000000 |
| Simpson 1/3 | 10 | 0.3333333333 |
| Simpson 3/8 | 9 | 0.3333333333 |

Nilai integral eksak dari fungsi tersebut adalah 0.3333333333.

## 8. Link Aplikasi

Aplikasi dapat diakses melalui Streamlit Community Cloud:

https://integral-numerik-yovita.streamlit.app/

## 9. Identitas Proyek

**Nama Proyek:** Aplikasi Penyelesaian Integral Numerik  
**Mata Kuliah:** Komputasi Numerik  
**Tugas:** Tugas 2  
**Repository GitHub:** https://github.com/yovitamau05/Integral-Numerik

---

Aplikasi ini dibuat sebagai implementasi pembelajaran metode integrasi numerik menggunakan Python.
