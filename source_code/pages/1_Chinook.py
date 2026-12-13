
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


# Koneksi database
load_dotenv()

def get_engine():
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")

    return create_engine(
        f"mysql+pymysql://{user}:{password}@{host}:{port}/chinook"
    )

engine = get_engine()


def ambil_data(query, params=None):
    with engine.connect() as conn:
        return pd.read_sql(
            text(query), conn, params=params
        )
    
# Judul dashboard
st.title("📢 Chinook Music Store Analytics📢")
st.write("Analisis Penjualan dan Preferensi Musik")
st.divider()

# Filter Negara dan Genre
daftar_negara = ambil_data("""
SELECT DISTINCT Country
FROM customer
ORDER BY Country
""")

daftar_genre = ambil_data("""
SELECT DISTINCT Name
FROM genre
ORDER BY Name
""")

st.subheader("Filter Data")

col1, col2 = st.columns(2)

with col1:
    negara_pilihan = st.selectbox(
        "Pilih Negara",
        ["Semua"] + daftar_negara["Country"].tolist()
    )

with col2:
    genre_pilihan = st.selectbox(
        "Pilih Genre Musik",
        ["Semua"] + daftar_genre["Name"].tolist()
    )

params = {
    "negara": negara_pilihan,
    "genre": genre_pilihan
}

st.divider()

# Mengambil data KPI berdasarkan filter
kpi = ambil_data("""
SELECT
    COALESCE(SUM(x.pendapatan), 0) AS pendapatan,
    COUNT(*) AS transaksi,
    COALESCE(AVG(x.pendapatan), 0) AS rata_rata
FROM (
    SELECT
        i.InvoiceId,
        SUM(il.UnitPrice * il.Quantity) AS pendapatan
    FROM invoice i
    JOIN customer c ON i.CustomerId = c.CustomerId
    JOIN invoiceline il ON i.InvoiceId = il.InvoiceId
    JOIN track t ON il.TrackId = t.TrackId
    JOIN genre g ON t.GenreId = g.GenreId
    WHERE (:negara = 'Semua' OR c.Country = :negara)
      AND (:genre = 'Semua' OR g.Name = :genre)
    GROUP BY i.InvoiceId
) x
""", params)


# Menampilkan KPI
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Pendapatan",
    f"${kpi['pendapatan'][0]:,.2f}"
)

col2.metric(
    "Jumlah Transaksi",
    f"{kpi['transaksi'][0]:,}"
)

col3.metric(
    "Rata-rata Transaksi",
    f"${kpi['rata_rata'][0]:,.2f}"
)

st.divider()


# Pendapatan berdasarkan genre
genre = ambil_data("""
SELECT
    g.Name AS Genre,
    SUM(il.UnitPrice * il.Quantity) AS Pendapatan
FROM invoiceline il
JOIN invoice i ON il.InvoiceId = i.InvoiceId
JOIN customer c ON i.CustomerId = c.CustomerId
JOIN track t ON il.TrackId = t.TrackId
JOIN genre g ON t.GenreId = g.GenreId
WHERE (:negara = 'Semua' OR c.Country = :negara)
  AND (:genre = 'Semua' OR g.Name = :genre)
GROUP BY g.Name
ORDER BY Pendapatan DESC
""", params)

st.subheader("Pendapatan Berdasarkan Genre")
st.bar_chart(
    genre.set_index("Genre")["Pendapatan"]
)


# Tren pendapatan bulanan berdasarkan filter
tren = ambil_data("""
SELECT
    DATE_FORMAT(i.InvoiceDate, '%Y-%m') AS Periode,
    SUM(il.UnitPrice * il.Quantity) AS Pendapatan
FROM invoice i
JOIN customer c ON i.CustomerId = c.CustomerId
JOIN invoiceline il ON i.InvoiceId = il.InvoiceId
JOIN track t ON il.TrackId = t.TrackId
JOIN genre g ON t.GenreId = g.GenreId
WHERE (:negara = 'Semua' OR c.Country = :negara)
  AND (:genre = 'Semua' OR g.Name = :genre)
GROUP BY DATE_FORMAT(i.InvoiceDate, '%Y-%m')
ORDER BY Periode
""", params)

st.subheader("Tren Pendapatan Bulanan")
st.line_chart(
    tren.set_index("Periode")["Pendapatan"]
)


# Jumlah transaksi berdasarkan negara sesuai filter
negara = ambil_data("""
SELECT
    c.Country AS Negara,
    COUNT(DISTINCT i.InvoiceId) AS Jumlah_Transaksi
FROM customer c
JOIN invoice i ON c.CustomerId = i.CustomerId
JOIN invoiceline il ON i.InvoiceId = il.InvoiceId
JOIN track t ON il.TrackId = t.TrackId
JOIN genre g ON t.GenreId = g.GenreId
WHERE (:negara = 'Semua' OR c.Country = :negara)
  AND (:genre = 'Semua' OR g.Name = :genre)
GROUP BY c.Country
ORDER BY Jumlah_Transaksi DESC
""", params)

st.subheader("Jumlah Transaksi Berdasarkan Negara")

st.bar_chart(
    negara.set_index("Negara")["Jumlah_Transaksi"]
)


# Tabel 10 pelanggan dengan pembelian tertinggi sesuai filter
pelanggan = ambil_data("""
SELECT
    c.CustomerId,
    CONCAT(c.FirstName, ' ', c.LastName) AS Nama_Pelanggan,
    c.Country AS Negara,
    COUNT(DISTINCT i.InvoiceId) AS Jumlah_Transaksi,
    SUM(il.UnitPrice * il.Quantity) AS Total_Pembelian
FROM customer c
JOIN invoice i ON c.CustomerId = i.CustomerId
JOIN invoiceline il ON i.InvoiceId = il.InvoiceId
JOIN track t ON il.TrackId = t.TrackId
JOIN genre g ON t.GenreId = g.GenreId
WHERE (:negara = 'Semua' OR c.Country = :negara)
  AND (:genre = 'Semua' OR g.Name = :genre)
GROUP BY
    c.CustomerId,
    c.FirstName,
    c.LastName,
    c.Country
ORDER BY Total_Pembelian DESC
LIMIT 10
""", params)

st.subheader("10 Pelanggan dengan Pembelian Tertinggi")

st.dataframe(
    pelanggan,
    use_container_width=True,
    hide_index=True
)

# =====================================
# 10. INSIGHT HASIL ANALISIS
# =====================================

st.divider()
st.subheader("📌 Insight Hasil Analisis")

# Insight 1: Genre dengan pendapatan tertinggi
if not genre.empty:
    genre_tertinggi = genre.iloc[0]

    st.markdown(
        f"**1. Genre dengan Pendapatan Tertinggi**"
    )
    st.write(
        f"Genre {genre_tertinggi['Genre']} menghasilkan "
        f"pendapatan sebesar "
        f"${genre_tertinggi['Pendapatan']:,.2f}."
    )
else:
    st.write("1. Tidak terdapat data genre pada filter ini.")

# Insight 2: Negara dengan transaksi terbanyak
if not negara.empty:
    negara_tertinggi = negara.iloc[0]

    st.markdown(
        "**2. Negara dengan Jumlah Transaksi Terbanyak**"
    )
    st.write(
        f"Negara {negara_tertinggi['Negara']} memiliki "
        f"{int(negara_tertinggi['Jumlah_Transaksi'])} transaksi."
    )
else:
    st.write("2. Tidak terdapat data negara pada filter ini.")

# Insight 3: Pelanggan dengan pembelian tertinggi
if not pelanggan.empty:
    pelanggan_tertinggi = pelanggan.iloc[0]

    st.markdown(
        "**3. Pelanggan dengan Total Pembelian Tertinggi**"
    )
    st.write(
        f"{pelanggan_tertinggi['Nama_Pelanggan']} dari "
        f"{pelanggan_tertinggi['Negara']} memiliki total "
        f"pembelian sebesar "
        f"${pelanggan_tertinggi['Total_Pembelian']:,.2f}."
    )
else:
    st.write("3. Tidak terdapat data pelanggan pada filter ini.")