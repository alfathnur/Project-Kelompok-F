#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:36
# Distributed under terms of the MIT license.

"""
Halaman Visualisasi Bitcoin - Proyek Kelompok 007 (ELA6105)
"""

import os
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

try:
    import plotly.express as px
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False


def resolve_excel_path() -> str | None:
    for candidate in ["databitcoin terbaru_2.xlsx", "databitcoin terbaru.xlsx"]:
        if os.path.exists(candidate):
            return candidate
    return None


@st.cache_data
def load_btc_data(filepath: str) -> pd.DataFrame:
    xls = pd.ExcelFile(filepath)
    df = pd.read_excel(filepath, sheet_name=xls.sheet_names[0])

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    for col in ["Open", "High", "Low", "Close"]:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.strip()
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "Date" in df.columns:
        df = df.dropna(subset=["Date"]).sort_values("Date", ascending=True).reset_index(drop=True)
        df["Tahun"] = df["Date"].dt.year

    if "High" in df.columns and "Low" in df.columns:
        df["Spread_HL"] = df["High"] - df["Low"]

    return df


# ==============================
# HEADER HALAMAN
# ==============================

st.markdown("""
<div class="hero" style="padding: 26px 32px;">
<div class="hero-label">GRAFIK & ANALISIS VISUAL</div>
<div class="hero-title" style="font-size: 28px;">Visualisasi Data <span class="gold-text">Bitcoin</span></div>
<div class="hero-desc">Eksplorasi visual pergerakan harga historis, volatilitas harian (High - Low), dan distribusi harga Bitcoin.</div>
</div>
""", unsafe_allow_html=True)

excel_path = resolve_excel_path()

if excel_path is None:
    st.error("File Excel tidak ditemukan. Pastikan 'databitcoin terbaru.xlsx' atau 'databitcoin terbaru_2.xlsx' berada satu folder dengan app.py.")
    st.stop()

df = load_btc_data(excel_path)

# ==============================
# KONTROL FILTER & GRAFIK
# ==============================

if "Tahun" in df.columns and not df["Tahun"].dropna().empty:
    min_yr = int(df["Tahun"].min())
    max_yr = int(df["Tahun"].max())

    col_f1, col_f2, col_f3 = st.columns([2, 1.5, 1.5])
    with col_f1:
        rentang_tahun = st.slider(
            "Rentang Tahun Visualisasi",
            min_value=min_yr,
            max_value=max_yr,
            value=(max(min_yr, max_yr - 4), max_yr)
        )
    with col_f2:
        opsi_kolom = [c for c in ["Close", "Open", "High", "Low"] if c in df.columns]
        kolom_utama = st.selectbox("Kolom Harga Utama", opsi_kolom if opsi_kolom else ["Close"])
    with col_f3:
        mode_grafik = st.selectbox(
            "Library Grafik",
            ["Plotly (Interaktif)", "Matplotlib"] if HAS_PLOTLY else ["Matplotlib"]
        )

    df_vis = df[
        (df["Tahun"] >= rentang_tahun[0]) & (df["Tahun"] <= rentang_tahun[1])
    ].copy()
else:
    kolom_utama = "Close"
    mode_grafik = "Plotly (Interaktif)" if HAS_PLOTLY else "Matplotlib"
    df_vis = df.copy()

# ==============================
# RINGKASAN ANGKA CEPAT
# ==============================

k1, k2, k3 = st.columns(3)
if kolom_utama in df_vis.columns and not df_vis[kolom_utama].dropna().empty:
    k1.metric(f"Rata-rata {kolom_utama}", f"${df_vis[kolom_utama].mean():,.2f}")
    k2.metric(f"Tertinggi {kolom_utama}", f"${df_vis[kolom_utama].max():,.2f}")
    k3.metric(f"Terendah {kolom_utama}", f"${df_vis[kolom_utama].min():,.2f}")

# ==============================
# 1. GRAFIK TREN HARGA WAKTU KE WAKTU
# ==============================

st.markdown("""
<div class="section-title">1. Tren Pergerakan Harga Bitcoin</div>
<div class="section-desc">Grafik deret waktu (time series) sesuai rentang tahun dan kolom yang dipilih.</div>
""", unsafe_allow_html=True)

if "Date" in df_vis.columns and kolom_utama in df_vis.columns:
    if mode_grafik == "Plotly (Interaktif)" and HAS_PLOTLY:
        fig_line = px.line(
            df_vis,
            x="Date",
            y=kolom_utama,
            title=f"Tren Harga {kolom_utama} Bitcoin (USD)",
            labels={"Date": "Tanggal", kolom_utama: "Harga (USD)"}
        )
        fig_line.update_traces(line=dict(color="#F7B928", width=2.2))
        fig_line.update_layout(
            plot_bgcolor="#161A1E",
            paper_bgcolor="#161A1E",
            font=dict(color="#EAECEF"),
            xaxis=dict(gridcolor="#2B3139"),
            yaxis=dict(gridcolor="#2B3139")
        )
        st.plotly_chart(fig_line, use_container_width=True)
    else:
        fig, ax = plt.subplots(figsize=(10, 4))
        fig.patch.set_facecolor("#161A1E")
        ax.set_facecolor("#161A1E")
        ax.plot(df_vis["Date"], df_vis[kolom_utama], color="#F7B928", linewidth=1.8, label=kolom_utama)
        ax.set_title(f"Tren Harga {kolom_utama} Bitcoin (USD)", color="#FFFFFF", fontsize=12, fontweight="bold")
        ax.set_xlabel("Tanggal", color="#B7BDC6")
        ax.set_ylabel("Harga (USD)", color="#B7BDC6")
        ax.tick_params(colors="#B7BDC6")
        ax.grid(True, color="#2B3139", linestyle="--", alpha=0.6)
        ax.legend(facecolor="#12161C", edgecolor="#2B3139", labelcolor="#F7B928")
        for spine in ax.spines.values():
            spine.set_color("#2B3139")
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

# ==============================
# 2. DUA GRAFIK PENDUKUNG (VOLATILITAS & DISTRIBUSI)
# ==============================

st.markdown("""
<div class="section-title">2. Rentang Fluktuasi Tahunan & Distribusi Harga</div>
<div class="section-desc">Perbandingan rata-rata selisih High-Low per tahun serta sebaran frekuensi harga.</div>
""", unsafe_allow_html=True)

c_left, c_right = st.columns(2)

with c_left:
    if "Tahun" in df_vis.columns and "Spread_HL" in df_vis.columns:
        spread_yr = df_vis.groupby("Tahun", as_index=False)["Spread_HL"].mean()
        if mode_grafik == "Plotly (Interaktif)" and HAS_PLOTLY:
            fig_bar = px.bar(
                spread_yr,
                x="Tahun",
                y="Spread_HL",
                title="Rata-rata Rentang (High - Low) per Tahun",
                labels={"Spread_HL": "Rata-rata Spread (USD)"}
            )
            fig_bar.update_traces(marker_color="#F7931A")
            fig_bar.update_layout(
                plot_bgcolor="#161A1E",
                paper_bgcolor="#161A1E",
                font=dict(color="#EAECEF"),
                xaxis=dict(gridcolor="#2B3139"),
                yaxis=dict(gridcolor="#2B3139")
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            fig2, ax2 = plt.subplots(figsize=(6, 4))
            fig2.patch.set_facecolor("#161A1E")
            ax2.set_facecolor("#161A1E")
            ax2.bar(spread_yr["Tahun"].astype(str), spread_yr["Spread_HL"], color="#F7931A")
            ax2.set_title("Rata-rata Rentang (High - Low) per Tahun", color="#FFFFFF", fontsize=11, fontweight="bold")
            ax2.set_xlabel("Tahun", color="#B7BDC6")
            ax2.set_ylabel("Spread (USD)", color="#B7BDC6")
            ax2.tick_params(colors="#B7BDC6")
            ax2.grid(True, axis="y", color="#2B3139", linestyle="--", alpha=0.6)
            for spine in ax2.spines.values():
                spine.set_color("#2B3139")
            st.pyplot(fig2, use_container_width=True)
            plt.close(fig2)

with c_right:
    if kolom_utama in df_vis.columns:
        if mode_grafik == "Plotly (Interaktif)" and HAS_PLOTLY:
            fig_hist = px.histogram(
                df_vis,
                x=kolom_utama,
                nbins=25,
                title=f"Distribusi Harga {kolom_utama} (USD)",
                labels={kolom_utama: "Harga (USD)", "count": "Frekuensi"}
            )
            fig_hist.update_traces(marker_color="#D4AF37")
            fig_hist.update_layout(
                plot_bgcolor="#161A1E",
                paper_bgcolor="#161A1E",
                font=dict(color="#EAECEF"),
                xaxis=dict(gridcolor="#2B3139"),
                yaxis=dict(gridcolor="#2B3139")
            )
            st.plotly_chart(fig_hist, use_container_width=True)
        else:
            fig3, ax3 = plt.subplots(figsize=(6, 4))
            fig3.patch.set_facecolor("#161A1E")
            ax3.set_facecolor("#161A1E")
            ax3.hist(df_vis[kolom_utama].dropna(), bins=25, color="#D4AF37", edgecolor="#0B0E11")
            ax3.set_title(f"Distribusi Harga {kolom_utama} (USD)", color="#FFFFFF", fontsize=11, fontweight="bold")
            ax3.set_xlabel("Harga (USD)", color="#B7BDC6")
            ax3.set_ylabel("Frekuensi", color="#B7BDC6")
            ax3.tick_params(colors="#B7BDC6")
            ax3.grid(True, axis="y", color="#2B3139", linestyle="--", alpha=0.6)
            for spine in ax3.spines.values():
                spine.set_color("#2B3139")
            st.pyplot(fig3, use_container_width=True)
            plt.close(fig3)

# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
<span style="color: #F7B928; font-weight: 700;">₿ BITCOIN ANALYTICS</span><br>
Kelompok 007 • Data Visualization
</div>
""", unsafe_allow_html=True)
