import streamlit as st

st.set_page_config(
    page_title="Bitcoin Analytics",
    page_icon="₿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# CUSTOM CSS (BLACK & GOLD THEME)
# ==============================

st.markdown("""
<style>
.stApp {
    background-color: #0B0E11;
    color: #EAECEF;
}

header[data-testid="stHeader"] {
    background-color: transparent;
}

[data-testid="stSidebar"] {
    background-color: #12161C;
    border-right: 1px solid #2B3139;
}

[data-testid="stSidebar"] * {
    color: #EAECEF;
}

.sidebar-title {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 4px;
    color: #F7B928;
}

.sidebar-subtitle {
    font-size: 12px;
    color: #848E9C;
    margin-bottom: 25px;
}

.menu-item {
    padding: 11px 14px;
    margin-bottom: 8px;
    border-radius: 8px;
    color: #B7BDC6;
    font-size: 14px;
    transition: 0.2s ease;
}

.menu-item:hover {
    background-color: #1E2329;
    color: #F7B928;
}

.menu-active {
    background: linear-gradient(90deg, #F7931A 0%, #D4AF37 100%);
    color: #0B0E11 !important;
    font-weight: 700;
}

.hero {
    background: linear-gradient(135deg, #161A1E 0%, #1E2329 100%);
    padding: 38px 40px;
    border-radius: 16px;
    border: 1px solid #2B3139;
    border-left: 5px solid #F7B928;
    margin-bottom: 25px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
}

.hero-label {
    color: #F7B928;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 12px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 36px;
    font-weight: 800;
    line-height: 1.3;
    margin-bottom: 12px;
}

.gold-text {
    color: #F7B928;
}

.hero-desc {
    color: #B7BDC6;
    font-size: 15px;
    line-height: 1.7;
    max-width: 750px;
}

.section-title {
    color: #FFFFFF;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 5px;
}

.section-desc {
    color: #848E9C;
    font-size: 13px;
    margin-bottom: 18px;
}

.info-card {
    background-color: #161A1E;
    padding: 24px;
    border-radius: 13px;
    border: 1px solid #2B3139;
    min-height: 160px;
    transition: 0.25s ease;
}

.info-card:hover {
    border-color: #F7B928;
    transform: translateY(-4px);
    box-shadow: 0 6px 20px rgba(247, 185, 40, 0.12);
}

.card-icon {
    font-size: 26px;
    margin-bottom: 12px;
}

.card-title {
    color: #F7B928;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 8px;
}

.card-desc {
    color: #B7BDC6;
    font-size: 13px;
    line-height: 1.6;
}

hr {
    border-color: #2B3139;
}

.footer {
    text-align: center;
    color: #848E9C;
    font-size: 12px;
    padding: 25px 0 10px 0;
    letter-spacing: 0.5px;
}
</style>
""", unsafe_allow_html=True)


# ==============================
# SIDEBAR
# ==============================

with st.sidebar:
    st.markdown("""
<div class="sidebar-title">₿ BITCOIN ANALYTICS</div>
<div class="sidebar-subtitle">Crypto Market & On-Chain Data</div>
""", unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
<div class="menu-item menu-active">🏠 &nbsp; Halaman Utama</div>
<div class="menu-item">💰 &nbsp; Harga & Market Cap</div>
<div class="menu-item">⛓️ &nbsp; Data On-Chain</div>
<div class="menu-item">⛏️ &nbsp; Mining & Halving</div>
<div class="menu-item">📈 &nbsp; Analisis Teknikal</div>
""", unsafe_allow_html=True)

    st.markdown("---")
    st.caption("Bitcoin Data Analytics & Visualization")


# ==============================
# HERO / OPENING PAGE
# ==============================

st.markdown("""
<div class="hero">
<div class="hero-label">MARKET & BLOCKCHAIN DATA</div>
<div class="hero-title">Memahami <span class="gold-text">Bitcoin</span><br>Melalui Data</div>
<div class="hero-desc">Visualisasi dan analisis data pasar Bitcoin secara menyeluruh untuk memantau pergerakan harga, aktivitas on-chain, dinamika mining, dan tren historis secara lebih informatif.</div>
</div>
""", unsafe_allow_html=True)


# ==============================
# INTRODUCTION
# ==============================

st.markdown("""
<div class="section-title">Bitcoin dalam Angka</div>
<div class="section-desc">Jelajahi berbagai metrik dan informasi utama mengenai ekosistem Bitcoin.</div>
""", unsafe_allow_html=True)


# ==============================
# INFORMATION CARDS
# ==============================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
<div class="info-card">
<div class="card-icon">💰</div>
<div class="card-title">Harga & Market Cap</div>
<div class="card-desc">Informasi mengenai pergerakan harga Bitcoin, volume perdagangan, serta kapitalisasi pasar dari waktu ke waktu.</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="info-card">
<div class="card-icon">⛓️</div>
<div class="card-title">Data On-Chain</div>
<div class="card-desc">Gambaran aktivitas jaringan blockchain, jumlah transaksi harian, dan pergerakan dompet aktif secara global.</div>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="info-card">
<div class="card-icon">⛏️</div>
<div class="card-title">Mining & Halving</div>
<div class="card-desc">Informasi seputar hash rate jaringan, tingkat kesulitan mining, serta siklus pasokan dan jadwal halving Bitcoin.</div>
</div>
""", unsafe_allow_html=True)


# ==============================
# CLOSING INFORMATION
# ==============================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="hero" style="padding: 25px 30px;">
<div class="hero-label">TENTANG DASHBOARD</div>
<div class="card-title" style="font-size: 18px;">Menganalisis Dinamika Aset Digital Terbesar</div>
<div class="card-desc">Dashboard ini menyajikan informasi ekosistem Bitcoin melalui visualisasi data yang modern, terstruktur, dan mudah dipahami.</div>
</div>
""", unsafe_allow_html=True)


# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
<span style="color: #F7B928; font-weight: 700;">₿ BITCOIN ANALYTICS</span><br>
Crypto Market & On-Chain Data Visualization
</div>
""", unsafe_allow_html=True)
