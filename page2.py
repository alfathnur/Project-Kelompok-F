#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""
Halaman Data Bitcoin - Proyek Kelompok 007 (ELA6105)
"""

import pandas as pd
import streamlit as st

FILE_PATH = "databitcoin terbaru.xlsx"


@st.cache_data
def load_data():
    df = pd.read_excel(FILE_PATH, sheet_name="Sheet1")

    # Bersihkan kolom Date menjadi datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Bersihkan karakter '$' dan ',' lalu ubah ke numerik
    for col in ["Open", "High", "Low", "Close"]:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip()
        )
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Date"]).sort_values("Date", ascending=False).reset_index(drop=True)
    df["Tahun"] = df["Date"].dt.year
    return df


df = load_data()

# ==============================
# HERO HEADER
# ==============================

st.markdown("""
<div class="hero" style="padding: 26px 32px;">
<div class="hero-label">DATASET & METRIK</div>
<div class="hero-title" style="font-size: 28px;">Data <span class="gold-text">Bitcoin</span></div>
<div class="hero-desc">Eksplorasi dataset historis Bitcoin (<b>databitcoin terbaru.xlsx</b>) mencakup harga Open, High, Low, dan Close.</div>
</div>
""", unsafe_allow_html=True)

# ==============================
# FILTER TAHUN
# ==============================

min_yr = int(df["Tahun"].min())
max_yr = int(df["Tahun"].max())

col_f1, col_f2 = st.columns([3, 1])
with col_f1:
    rentang_tahun = st.slider(
        "Filter Rentang Tahun",
        min_value=min_yr,
        max_value=max_yr,
        value=(min_yr, max_yr)
    )
with col_f2:
    urutan = st.selectbox("Urutan Tanggal", ["Terbaru → Terlama", "Terlama → Terbaru"])

filtered_df = df[
    (df["Tahun"] >= rentang_tahun[0]) & (df["Tahun"] <= rentang_tahun[1])
].copy()

if urutan == "Terlama → Terbaru":
    filtered_df = filtered_df.sort_values("Date", ascending=True)
else:
    filtered_df = filtered_df.sort_values("Date", ascending=False)

# ==============================
# KPI METRICS
# ==============================

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Data (Baris)", f"{len(filtered_df):,}")
m2.metric("Harga Close Terbaru", f"${filtered_df.sort_values('Date', ascending=False)['Close'].iloc[0]:,.2f}")
m3.metric("Harga High Tertinggi", f"${filtered_df['High'].max():,.2f}")
m4.metric("Harga Low Terendah", f"${filtered_df['Low'].min():,.2f}")

# ==============================
# TABEL DATA
# ==============================

st.markdown("""
<div class="section-title">Tabel Data Historis Bitcoin</div>
<div class="section-desc">Data telah dibersihkan dari format teks ($) dan koma agar siap dianalisis.</div>
""", unsafe_allow_html=True)

tampil_df = filtered_df[["Date", "Open", "High", "Low", "Close"]].copy()
tampil_df["Date"] = tampil_df["Date"].dt.strftime("%Y-%m-%d")

st.dataframe(
    tampil_df,
    use_container_width=True,
    hide_index=True
)

# Tombol download hasil filter ke CSV
csv_data = tampil_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Data Filter (CSV)",
    data=csv_data,
    file_name="bitcoin_filtered.csv",
    mime="text/csv"
)

# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
<span style="color: #F7B928; font-weight: 700;">₿ BITCOIN ANALYTICS</span><br>
Kelompok 007 • Data Explorer
</div>
""", unsafe_allow_html=True)
