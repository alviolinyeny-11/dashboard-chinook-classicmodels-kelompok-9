
import streamlit as st

# 1. KONFIGURASI HALAMAN

st.set_page_config(
    page_title="Music & Retail Analytics",
    page_icon="📊",
    layout="wide"
)

# 2. CUSTOM CSS

st.markdown("""
<style>
.stApp {
    background-color: #F7F8FA;
}

.block-container {
    max-width: 1250px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

/* Header */
.header {
    background: #FFFFFF;
    padding: 30px 35px;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    margin-bottom: 28px;
}

.header h1 {
    color: #172B4D;
    font-size: 32px;
    font-weight: 700;
    margin: 0 0 10px 0;
}

.header p {
    color: #667085;
    font-size: 15px;
    margin: 0;
    line-height: 1.7;
}

/* Section title */
.section-title {
    color: #172B4D;
    font-size: 22px;
    font-weight: 650;
    margin: 30px 0 6px 0;
}

.section-description {
    color: #667085;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Dashboard cards */
.dashboard-card {
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 26px;
    min-height: 225px;
}

.dashboard-card .category {
    color: #2563EB;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 15px;
}

.dashboard-card h3 {
    color: #172B4D;
    font-size: 21px;
    font-weight: 650;
    margin-bottom: 10px;
}

.dashboard-card p {
    color: #667085;
    font-size: 14px;
    line-height: 1.7;
}

.dashboard-card .tagline {
    color: #2563EB;
    font-size: 13px;
    font-weight: 600;
    margin-top: 18px;
}

/* Team section */
.team-card {
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 25px;
}

.team-card h3 {
    color: #172B4D;
    font-size: 19px;
    margin-bottom: 5px;
}

.team-subtitle {
    color: #667085;
    font-size: 13px;
    margin-bottom: 18px;
}

.member-item {
    display: flex;
    align-items: center;
    background: #F8FAFC;
    border: 1px solid #EAECF0;
    border-radius: 8px;
    padding: 13px 16px;
    margin-bottom: 9px;
    color: #344054;
    font-size: 14px;
}

.member-number {
    color: #2563EB;
    font-weight: 700;
    margin-right: 14px;
}

/* Footer */
.footer {
    border-top: 1px solid #E5E7EB;
    margin-top: 35px;
    padding-top: 20px;
    text-align: center;
    color: #98A2B3;
    font-size: 12px;
}


/* SIDEBAR NAVIGATION */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5E7EB;
}

[data-testid="stSidebarNav"] {
    padding-top: 1.5rem;
}

[data-testid="stSidebarNav"] a {
    border-radius: 8px;
    margin-bottom: 6px;
    color: #475467;
    font-weight: 500;
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #EAF0FF;
    color: #2563EB;
    font-weight: 700;
}

[data-testid="stSidebarNav"] a:hover {
    background-color: #F2F4F7;
    color: #2563EB;
}
  

</style>
""", unsafe_allow_html=True)

# 3. HEADER

st.markdown("""
<div class="header">
<h1>Music & Retail Analytics Dashboard</h1>
<p>
Dashboard interaktif untuk menganalisis kinerja penjualan
dan perilaku pelanggan pada bisnis musik digital dan retail.
</p>
</div>
""", unsafe_allow_html=True)

# 4. INFORMASI DASHBOARD

st.markdown("""
<div class="section-title">Overview Dashboard</div>
<div class="section-description">
Eksplorasi data dan temukan informasi dari masing-masing database.
Gunakan navigasi di sebelah kiri untuk membuka dashboard.
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="dashboard-card">
    <div class="category">Digital Music Business</div>
    <h3>Chinook</h3>
    <p>
    Analisis penjualan dan preferensi musik yang mencakup
    pendapatan, transaksi, genre musik, serta pelanggan.
    </p>
    <div class="tagline">Music Sales Analytics</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dashboard-card">
    <div class="category">Retail Business</div>
    <h3>Classicmodels</h3>
    <p>
    Analisis kinerja penjualan dan produk yang mencakup
    total penjualan, pesanan, lini produk, serta pelanggan.
    </p>
    <div class="tagline">Retail Sales Analytics</div>
    </div>
    """, unsafe_allow_html=True)

# 5. ANGGOTA KELOMPOK

st.markdown("""
<div class="section-title">Tim Pengembang</div>
<div class="section-description">
Proyek Basis Data Statistika — Kelompok 9
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="team-card">
<h3>Kelompok JOSJIS</h3>
<div class="team-subtitle">Anggota Kelompok 9</div>

<div class="member-item">
<span class="member-number">01</span>
Ayudya Hesty Dwi Astuti (25031030011)
</div>

<div class="member-item">
<span class="member-number">02</span>
Kezia Putri Maharani (25031030009)
</div>

<div class="member-item">
<span class="member-number">03</span>
Yeny Alviolin (25031030018)
</div>

<div class="member-item">
<span class="member-number">04</span>
Muhammad Zaki (25031030007)
</div>
</div>
""", unsafe_allow_html=True)

# 6. FOOTER

st.markdown("""
<div class="footer">
Proyek Basis Data Statistika | Kelompok 9
<br>
Music & Retail Analytics Dashboard | 2026
</div>
""", unsafe_allow_html=True)
