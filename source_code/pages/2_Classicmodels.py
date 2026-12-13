
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os


# TEMA VISUAL DASHBOARD

st.markdown("""
<style>

/* Background dan layout */
.stApp {
    background-color: #F7F8FA;
}

.block-container {
    max-width: 1250px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

/* Judul dan subjudul */
h1, h2, h3 {
    color: #172B4D !important;
    font-weight: 650 !important;
}

p, label, .stMarkdown {
    color: #475467;
}

/* Garis pemisah */
hr {
    border-color: #E5E7EB;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 20px;
}

[data-testid="stMetricLabel"] {
    color: #667085;
}

[data-testid="stMetricValue"] {
    color: #172B4D;
    font-weight: 700;
}

/* Filter */
[data-baseweb="select"] > div {
    border-radius: 8px;
    border-color: #D0D5DD;
    background-color: #FFFFFF;
}

/* Grafik dan tabel */
[data-testid="stDataFrame"] {
    border: 1px solid #E5E7EB;
    border-radius: 10px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5E7EB;
}

</style>
""", unsafe_allow_html=True)

# 1. KONEKSI DATABASE

load_dotenv()

def get_engine():
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")

    return create_engine(
        f"mysql+pymysql://{user}:{password}@{host}:{port}/classicmodels"
    )

engine = get_engine()

def ambil_data(query, params=None):
    with engine.connect() as conn:
        return pd.read_sql(
            text(query), conn, params=params
        )

# 2. JUDUL DASHBOARD

st.title("💸 Classicmodels Sales Analytics 💸")
st.write("Analisis Kinerja Penjualan dan Produk")
st.divider()

# 3. MENYIAPKAN FILTER

daftar_negara = ambil_data("""
SELECT DISTINCT country
FROM customers
ORDER BY country
""")

daftar_produk = ambil_data("""
SELECT DISTINCT productLine
FROM productlines
ORDER BY productLine
""")

# 4. FILTER INTERAKTIF

st.subheader("Filter Data")

col1, col2 = st.columns(2)

with col1:
    negara_pilihan = st.selectbox(
        "Pilih Negara",
        ["Semua"] + daftar_negara["country"].tolist()
    )

with col2:
    produk_pilihan = st.selectbox(
        "Pilih Lini Produk",
        ["Semua"] + daftar_produk["productLine"].tolist()
    )

params = {
    "negara": negara_pilihan,
    "produk": produk_pilihan
}

st.divider()

# 5. KPI UTAMA

kpi = ambil_data("""
SELECT
    COUNT(DISTINCT o.orderNumber) AS jumlah_pesanan,
    SUM(od.quantityOrdered * od.priceEach) AS total_penjualan,
    SUM(od.quantityOrdered) AS jumlah_produk
FROM orders o
JOIN customers c
    ON o.customerNumber = c.customerNumber
JOIN orderdetails od
    ON o.orderNumber = od.orderNumber
JOIN products p
    ON od.productCode = p.productCode
WHERE (:negara = 'Semua' OR c.country = :negara)
  AND (:produk = 'Semua' OR p.productLine = :produk)
""", params)

jumlah_pesanan = kpi.loc[0, "jumlah_pesanan"]
total_penjualan = kpi.loc[0, "total_penjualan"]
jumlah_produk = kpi.loc[0, "jumlah_produk"]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Jumlah Pesanan",
    f"{int(jumlah_pesanan):,}"
)

col2.metric(
    "Total Penjualan",
    f"${total_penjualan:,.2f}"
    if pd.notna(total_penjualan) else "$0.00"
)

col3.metric(
    "Jumlah Produk Terjual",
    f"{int(jumlah_produk):,}"
    if pd.notna(jumlah_produk) else "0"
)

st.divider()

# 6. PENJUALAN BERDASARKAN LINI PRODUK

penjualan_produk = ambil_data("""
SELECT
    p.productLine AS Lini_Produk,
    SUM(od.quantityOrdered * od.priceEach) AS Total_Penjualan
FROM orders o
JOIN customers c
    ON o.customerNumber = c.customerNumber
JOIN orderdetails od
    ON o.orderNumber = od.orderNumber
JOIN products p
    ON od.productCode = p.productCode
WHERE (:negara = 'Semua' OR c.country = :negara)
  AND (:produk = 'Semua' OR p.productLine = :produk)
GROUP BY p.productLine
ORDER BY Total_Penjualan DESC
""", params)

st.subheader("Penjualan Berdasarkan Lini Produk")

st.bar_chart(
    penjualan_produk.set_index("Lini_Produk")["Total_Penjualan"]
)

st.divider()

# 7. TREN PENJUALAN BULANAN

tren = ambil_data("""
SELECT
    DATE_FORMAT(o.orderDate, '%Y-%m') AS Periode,
    SUM(od.quantityOrdered * od.priceEach) AS Total_Penjualan
FROM orders o
JOIN customers c
    ON o.customerNumber = c.customerNumber
JOIN orderdetails od
    ON o.orderNumber = od.orderNumber
JOIN products p
    ON od.productCode = p.productCode
WHERE (:negara = 'Semua' OR c.country = :negara)
  AND (:produk = 'Semua' OR p.productLine = :produk)
GROUP BY DATE_FORMAT(o.orderDate, '%Y-%m')
ORDER BY Periode
""", params)

st.subheader("Tren Penjualan Bulanan")

st.line_chart(
    tren.set_index("Periode")["Total_Penjualan"]
)

st.divider()

# 8. TOP 10 PRODUK TERLARIS

produk_terlaris = ambil_data("""
SELECT
    p.productName AS Nama_Produk,
    SUM(od.quantityOrdered) AS Jumlah_Terjual
FROM orders o
JOIN customers c
    ON o.customerNumber = c.customerNumber
JOIN orderdetails od
    ON o.orderNumber = od.orderNumber
JOIN products p
    ON od.productCode = p.productCode
WHERE (:negara = 'Semua' OR c.country = :negara)
  AND (:produk = 'Semua' OR p.productLine = :produk)
GROUP BY p.productCode, p.productName
ORDER BY Jumlah_Terjual DESC
LIMIT 10
""", params)

st.subheader("10 Produk Terlaris")

st.bar_chart(
    produk_terlaris.set_index("Nama_Produk")["Jumlah_Terjual"]
)

st.divider()

# 9. ANALISIS 10 PELANGGAN TERATAS

pelanggan = ambil_data("""
SELECT
    c.customerNumber AS ID_Pelanggan,
    CONCAT(c.contactFirstName, ' ', c.contactLastName) AS Nama_Pelanggan,
    c.country AS Negara,
    COUNT(DISTINCT o.orderNumber) AS Jumlah_Pesanan,
    SUM(od.quantityOrdered * od.priceEach) AS Total_Pembelian
FROM customers c
JOIN orders o
    ON c.customerNumber = o.customerNumber
JOIN orderdetails od
    ON o.orderNumber = od.orderNumber
JOIN products p
    ON od.productCode = p.productCode
WHERE (:negara = 'Semua' OR c.country = :negara)
  AND (:produk = 'Semua' OR p.productLine = :produk)
GROUP BY c.customerNumber, c.contactFirstName,
         c.contactLastName, c.country
ORDER BY Total_Pembelian DESC
LIMIT 10
""", params)

st.subheader("10 Pelanggan dengan Pembelian Tertinggi")

st.dataframe(
    pelanggan,
    use_container_width=True,
    hide_index=True
)

st.divider()

# 10. INSIGHT HASIL ANALISIS

st.subheader("📌 Insight Hasil Analisis")

if not penjualan_produk.empty and not produk_terlaris.empty and not pelanggan.empty:

    produk_unggulan = penjualan_produk.iloc[0]
    produk_terlaris_utama = produk_terlaris.iloc[0]
    pelanggan_unggulan = pelanggan.iloc[0]

    st.markdown(
        f"""
        **1. Lini Produk dengan Penjualan Tertinggi**

        Lini produk {produk_unggulan['Lini_Produk']} menghasilkan
        penjualan tertinggi sebesar
        ${produk_unggulan['Total_Penjualan']:,.2f}.

        **2. Produk Paling Laris**

        Produk {produk_terlaris_utama['Nama_Produk']}
        menjadi produk dengan jumlah penjualan tertinggi,
        yaitu {int(produk_terlaris_utama['Jumlah_Terjual']):,} unit.

        **3. Pelanggan dengan Pembelian Tertinggi**

        {pelanggan_unggulan['Nama_Pelanggan']} dari
        {pelanggan_unggulan['Negara']} memiliki total pembelian
        tertinggi sebesar
        ${pelanggan_unggulan['Total_Pembelian']:,.2f}.
        """
    )

else:
    st.info("Data belum tersedia untuk menghasilkan insight.")
