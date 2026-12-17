#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-21 09:22
# Distributed under terms of the MIT license.

"""
Page 4: Profile - Proyek Kelompok 007 (ELA6105)
"""

import os
import streamlit as st

FOTO_BARENG = "foto bareng.jpeg"

ANGGOTA_KELOMPOK = [
    {
        "nama": "Muh. Ananda Rezqullah",
        "peran": "Anggota Kelompok 007",
        "foto": "nanda.jpeg",
    },
    {
        "nama": "Bangsawan Putra Gumay",
        "peran": "Anggota Kelompok 007",
        "foto": "gumay.jpeg",
    },
    {
        "nama": "Al-fath Nur Dzakiy",
        "peran": "Anggota Kelompok 007",
        "foto": "al-fath.jpeg",
    },
    {
        "nama": "Shandy Putra Irwansyah",
        "peran": "Anggota Kelompok 007",
        "foto": "shandy.jpeg",
    },
]


def tampilkan_foto(path_foto: str, caption: str):
    if os.path.exists(path_foto):
        st.image(path_foto, caption=caption, use_container_width=True)
    else:
        st.warning(f"File belum ada di folder proyek: `{path_foto}`")


# ==============================
# HEADER HALAMAN
# ==============================

st.markdown("""
<div class="hero" style="padding: 26px 32px;">
<div class="hero-label">TIM PENYUSUN • KELOMPOK 007</div>
<div class="hero-title" style="font-size: 28px;">Profil <span class="gold-text">Pembuat Website</span></div>
<div class="hero-desc">Dokumentasi tim pengembang aplikasi analitik Bitcoin untuk tugas kelompok mata kuliah ELA6105.</div>
</div>
""", unsafe_allow_html=True)

# ==============================
# FOTO 1: FOTO BARENG
# ==============================

st.markdown("""
<div class="section-title">Foto Bersama Kelompok 007</div>
<div class="section-desc">Dokumentasi kebersamaan anggota tim di luar kelas.</div>
""", unsafe_allow_html=True)

col_f1, col_f2, col_f3 = st.columns([1, 2, 1])
with col_f2:
    tampilkan_foto(FOTO_BARENG, "Foto Bersama Kelompok 007")

# ==============================
# FOTO 2 - 5: PROFIL PER ANGGOTA
# ==============================

st.markdown("""
<div class="section-title">Profil Anggota Kelompok</div>
<div class="section-desc">Daftar anggota Kelompok 007 beserta foto profil masing-masing.</div>
""", unsafe_allow_html=True)

cols = st.columns(4)
for idx, anggota in enumerate(ANGGOTA_KELOMPOK):
    with cols[idx]:
        st.markdown(f"""
<div class="info-card" style="padding: 16px; min-height: 110px;">
<div class="card-title" style="margin-bottom: 4px;">{anggota["nama"]}</div>
<div class="card-desc">{anggota["peran"]}</div>
</div>
""", unsafe_allow_html=True)
        tampilkan_foto(anggota["foto"], anggota["nama"])

# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
<span style="color: #F7B928; font-weight: 700;">₿ BITCOIN ANALYTICS</span><br>
Kelompok 007 • ELA6105
</div>
""", unsafe_allow_html=True)
