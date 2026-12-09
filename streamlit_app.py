!pip install streamlit

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Prediksi Churn Pelanggan",
    page_icon="📊",
    layout="centered"
)

st.title("Prediksi Churn Pelanggan")
st.subheader("Layanan Telekomunikasi")
st.write(
    "Aplikasi ini dibuat untuk membantu memprediksi "
    "kemungkinan pelanggan berhenti menggunakan layanan "
    "telekomunikasi."
)

st.divider()

st.header("Input Data Pelanggan")

tenure = st.number_input(
    "Lama berlangganan (bulan)",
    min_value=0,
    max_value=100,
    value=12
)

monthly_charges = st.number_input(
    "Biaya bulanan",
    min_value=0.0,
    value=70.0
)

contract = st.selectbox(
    "Jenis kontrak",
    ["Month-to-month", "One year", "Two year"]
)

payment_method = st.selectbox(
    "Metode pembayaran",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

if st.button("Proses Data"):
    st.success("Data pelanggan berhasil dimasukkan.")
    st.write("Ringkasan data:")
    st.write({
        "Lama berlangganan": tenure,
        "Biaya bulanan": monthly_charges,
        "Jenis kontrak": contract,
        "Metode pembayaran": payment_method
    })

    st.info(
        "Antarmuka aplikasi berhasil dijalankan. "
        "Prediksi churn belum aktif karena model Machine Learning "
        "terlatih belum dihubungkan."
    )

st.divider()
st.caption("Proyek Machine Learning - Metode CRISP-DM")
