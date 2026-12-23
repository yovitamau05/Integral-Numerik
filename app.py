
# ============================================================
# APLIKASI PENYELESAIAN INTEGRAL NUMERIK
# Menggunakan Streamlit, NumPy, SymPy, dan Matplotlib
#
# Metode:
# 1. Metode Trapesium
# 2. Metode Simpson 1/3
# 3. Metode Simpson 3/8
# ============================================================


# 1. IMPORT LIBRARY
import streamlit as st
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import pandas as pd


# 2. KONFIGURASI HALAMAN
st.set_page_config(
    page_title="Aplikasi Integral Numerik",
    page_icon="∫",
    layout="wide"
)


# 3. JUDUL DAN DESKRIPSI APLIKASI
st.title("∫ Aplikasi Penyelesaian Integral Numerik")

st.write(
    """
    Aplikasi ini digunakan untuk menghitung integral tentu
    menggunakan metode numerik. Pengguna dapat memasukkan
    fungsi matematika, batas integral, jumlah partisi,
    dan memilih metode perhitungan.
    """
)

st.divider()


# 4. MEMBUAT VARIABEL MATEMATIKA
x = sp.symbols("x")


# 5. INPUT DATA DARI PENGGUNA
st.subheader("Input Data Integral")

col1, col2 = st.columns(2)

with col1:
    fungsi = st.text_input(
        "Masukkan fungsi f(x):",
        value="x**2",
        help="Contoh: x**2, sin(x), exp(x), atau x**3 + 2*x"
    )

    batas_bawah = st.number_input(
        "Batas bawah (a)",
        value=0.0,
        step=0.1
    )

with col2:
    batas_atas = st.number_input(
        "Batas atas (b)",
        value=1.0,
        step=0.1
    )

    jumlah_partisi = st.number_input(
        "Jumlah partisi (n)",
        min_value=1,
        max_value=10000,
        value=10,
        step=1
    )


# 6. PILIHAN METODE INTEGRASI
metode = st.selectbox(
    "Pilih metode integrasi numerik:",
    [
        "Trapesium",
        "Simpson 1/3",
        "Simpson 3/8"
    ]
)


# 7. TOMBOL UNTUK MEMULAI PERHITUNGAN
if st.button("Hitung Integral", type="primary"):

    # 8. VALIDASI INPUT
    if not fungsi.strip():
        st.error("Fungsi matematika tidak boleh kosong.")

    elif batas_bawah == batas_atas:
        st.error("Batas bawah dan batas atas tidak boleh sama.")

    elif (
        metode == "Simpson 1/3"
        and jumlah_partisi % 2 != 0
    ):
        st.error(
            "Metode Simpson 1/3 membutuhkan jumlah partisi genap."
        )

    elif (
        metode == "Simpson 3/8"
        and jumlah_partisi % 3 != 0
    ):
        st.error(
            "Metode Simpson 3/8 membutuhkan jumlah partisi "
            "yang merupakan kelipatan 3."
        )

    else:
        try:

            # 9. MEMBACA DAN MEMERIKSA FUNGSI MATEMATIKA
            fungsi_simbolik = sp.sympify(
                fungsi,
                locals={
                    "x": x,
                    "sin": sp.sin,
                    "cos": sp.cos,
                    "tan": sp.tan,
                    "exp": sp.exp,
                    "log": sp.log,
                    "sqrt": sp.sqrt,
                    "pi": sp.pi,
                    "E": sp.E
                }
            )

            # Memastikan fungsi hanya menggunakan variabel x
            if fungsi_simbolik.free_symbols - {x}:
                raise ValueError(
                    "Fungsi hanya boleh menggunakan variabel x."
                )

            # Mengubah fungsi simbolik menjadi fungsi numerik
            f = sp.lambdify(
                x,
                fungsi_simbolik,
                modules=["numpy"]
            )

            # 10. MENGHITUNG LEBAR PARTISI
            n = int(jumlah_partisi)

            h = (
                batas_atas - batas_bawah
            ) / n

            # Membuat titik-titik partisi
            titik = np.linspace(
                batas_bawah,
                batas_atas,
                n + 1
            )

            # Menghitung nilai fungsi pada setiap titik
            nilai = np.asarray(
                f(titik),
                dtype=float
            )

            # Memastikan hasil fungsi berupa nilai yang valid
            if nilai.ndim == 0:
                nilai = np.full(n + 1, float(nilai))

            if (
                nilai.shape != (n + 1,)
                or not np.all(np.isfinite(nilai))
            ):
                raise ValueError(
                    "Fungsi menghasilkan nilai yang tidak valid "
                    "pada interval yang dipilih."
                )

            # 11. MENGHITUNG INTEGRAL NUMERIK

            # METODE TRAPESIUM
            if metode == "Trapesium":

                hasil = h * (
                    0.5 * nilai[0]
                    + np.sum(nilai[1:-1])
                    + 0.5 * nilai[-1]
                )

                penjelasan = """
                **Rumus Metode Trapesium:**

                I = h/2 [f(x0) + 2f(x1) + ... +
                2f(xn-1) + f(xn)]

                Metode ini menghitung luas integral dengan
                membagi daerah menjadi beberapa trapesium.
                """

            # METODE SIMPSON 1/3
            elif metode == "Simpson 1/3":

                hasil = (h / 3) * (
                    nilai[0]
                    + nilai[-1]
                    + 4 * np.sum(nilai[1:-1:2])
                    + 2 * np.sum(nilai[2:-1:2])
                )

                penjelasan = """
                **Rumus Metode Simpson 1/3:**

                I = h/3 [f(x0) + 4f(x1) + 2f(x2)
                + ... + 4f(xn-1) + f(xn)]

                Metode ini menggunakan pendekatan polinom
                kuadrat untuk menghitung luas integral.
                """

            # METODE SIMPSON 3/8
            else:

                hasil = (3 * h / 8) * (
                    nilai[0]
                    + nilai[-1]
                    + 3 * np.sum([
                        nilai[i]
                        for i in range(1, n)
                        if i % 3 != 0
                    ])
                    + 2 * np.sum([
                        nilai[i]
                        for i in range(3, n, 3)
                    ])
                )

                penjelasan = """
                **Rumus Metode Simpson 3/8:**

                I = 3h/8 [f(x0) + 3f(x1) + 3f(x2)
                + 2f(x3) + ... + f(xn)]

                Metode ini menggunakan pendekatan polinom
                kubik untuk menghitung luas integral.
                """

            # 12. MENAMPILKAN HASIL PERHITUNGAN
            st.divider()
            st.subheader("Hasil Perhitungan")

            st.success(
                f"Hasil integral numerik: {hasil:.10f}"
            )

            col3, col4, col5 = st.columns(3)

            col3.metric(
                "Metode",
                metode
            )

            col4.metric(
                "Jumlah Partisi",
                n
            )

            col5.metric(
                "Lebar Partisi (h)",
                f"{h:.6f}"
            )

            # 13. MENAMPILKAN PENJELASAN METODE
            st.subheader("Penjelasan Metode")

            st.markdown(penjelasan)

            # 14. MEMBUAT TABEL PERHITUNGAN
            st.subheader("Tabel Perhitungan")

            tabel = pd.DataFrame({
                "No": range(1, n + 2),
                "Titik x": titik,
                "Nilai f(x)": nilai
            })

            st.dataframe(
                tabel,
                use_container_width=True,
                hide_index=True
            )

            # 15. MENGHITUNG INTEGRAL EKSAK
            st.subheader("Perbandingan dengan Integral Eksak")

            try:
                integral_eksak = sp.integrate(
                    fungsi_simbolik,
                    (x, batas_bawah, batas_atas)
                )

                nilai_eksak = float(
                    sp.N(integral_eksak)
                )

                if not np.isfinite(nilai_eksak):
                    raise ValueError(
                        "Nilai integral eksak tidak terhingga."
                    )

                galat = abs(nilai_eksak - hasil)

                col6, col7, col8 = st.columns(3)

                col6.metric(
                    "Integral Eksak",
                    f"{nilai_eksak:.10f}"
                )

                col7.metric(
                    "Integral Numerik",
                    f"{hasil:.10f}"
                )

                col8.metric(
                    "Galat Absolut",
                    f"{galat:.10f}"
                )

            except Exception:
                st.info(
                    "Integral eksak tidak dapat dihitung "
                    "secara simbolik untuk fungsi ini."
                )

            # 16. MEMBUAT GRAFIK FUNGSI
            st.subheader("Grafik Fungsi Integral")

            xx = np.linspace(
                batas_bawah,
                batas_atas,
                300
            )

            yy = np.asarray(
                f(xx),
                dtype=float
            )

            if yy.ndim == 0:
                yy = np.full_like(xx, float(yy))

            if (
                yy.shape != xx.shape
                or not np.all(np.isfinite(yy))
            ):
                raise ValueError(
                    "Grafik tidak dapat dibuat karena terdapat "
                    "nilai fungsi yang tidak valid."
                )

            fig, ax = plt.subplots(figsize=(10, 5))

            ax.plot(
                xx,
                yy,
                label="f(x)",
                linewidth=2
            )

            ax.fill_between(
                xx,
                yy,
                0,
                alpha=0.3,
                label="Daerah Integral"
            )

            ax.scatter(
                titik,
                nilai,
                label="Titik Partisi",
                s=25
            )

            ax.set_title(
                "Grafik Fungsi dan Daerah Integral"
            )

            ax.set_xlabel("x")
            ax.set_ylabel("f(x)")
            ax.axhline(0, linewidth=0.8)
            ax.grid(True)
            ax.legend()

            st.pyplot(fig)
            plt.close(fig)

            # 17. KESIMPULAN
            st.subheader("Kesimpulan")

            st.write(
                f"""
                Berdasarkan perhitungan menggunakan
                **Metode {metode}**, diperoleh hasil integral
                sebesar **{hasil:.10f}** pada interval
                [{batas_bawah}, {batas_atas}] dengan
                jumlah partisi sebanyak **{n}**.
                """
            )

        # 18. MENANGANI KESALAHAN PROGRAM
        except Exception as e:

            st.error(
                f"Terjadi kesalahan dalam perhitungan: {e}"
            )


# 19. INFORMASI APLIKASI
st.divider()

st.caption(
    "Aplikasi Integral Numerik | "
    "Metode Trapesium, Simpson 1/3, dan Simpson 3/8"
)
