# Import library
import streamlit as st
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

# Konfigurasi halaman
st.set_page_config(
    page_title="Integral Numerik",
    page_icon="∫",
    layout="wide"
)

# Judul aplikasi
st.title("Aplikasi Penyelesaian Integral Numerik")
st.write("Perhitungan Integral Menggunakan Metode Numerik")

# Input fungsi
x = sp.symbols('x')

fungsi = st.text_input(
    "Masukkan fungsi f(x):",
    "x**2"
)

# Input batas integral
a = st.number_input("Batas bawah (a)", value=0.0)
b = st.number_input("Batas atas (b)", value=1.0)

# Input jumlah partisi
n = st.number_input(
    "Jumlah partisi",
    min_value=1,
    value=10
)

# Pilihan metode
metode = st.selectbox(
    "Pilih metode integral:",
    ["Trapesium", "Simpson 1/3", "Simpson 3/8"]
)

# Tombol perhitungan
if st.button("Hitung Integral"):

    # Mengubah fungsi menjadi fungsi numerik
    f = sp.lambdify(x, sp.sympify(fungsi), "numpy")

    # Menghitung lebar setiap partisi
    h = (b-a)/n

    # Membuat titik partisi
    titik = np.linspace(a, b, int(n)+1)

    # Menghitung nilai fungsi pada setiap titik
    nilai = np.array([f(t) for t in titik])

    # Metode Trapesium
    if metode == "Trapesium":
        hasil = h * (
            0.5*nilai[0]
            + np.sum(nilai[1:-1])
            + 0.5*nilai[-1]
        )

    # Metode Simpson 1/3
    elif metode == "Simpson 1/3":
        if n % 2 != 0:
            st.error("Jumlah partisi harus genap.")
            st.stop()

        hasil = (h/3) * (
            nilai[0] + nilai[-1]
            + 4*np.sum(nilai[1:-1:2])
            + 2*np.sum(nilai[2:-1:2])
        )

    # Metode Simpson 3/8
    else:
        if n % 3 != 0:
            st.error("Jumlah partisi harus kelipatan 3.")
            st.stop()

        hasil = (3*h/8) * (
            nilai[0] + nilai[-1]
            + 3*sum(nilai[i] for i in range(1, int(n))
                    if i % 3 != 0)
            + 2*sum(nilai[i] for i in range(3, int(n), 3))
        )

    # Menampilkan hasil
    st.success(f"Hasil integral: {hasil:.10f}")

    # Membuat grafik fungsi
    xx = np.linspace(a, b, 200)
    yy = f(xx)

    fig, ax = plt.subplots()
    ax.plot(xx, yy)
    ax.fill_between(xx, yy, alpha=0.3)
    ax.set_title("Grafik Integral Numerik")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid()

    st.pyplot(fig)
