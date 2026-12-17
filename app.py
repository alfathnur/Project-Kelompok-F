#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:29
# Distributed under terms of the MIT license.

"""
Template source code tugas kelompok ELA6105 - Bitcoin Analytics Theme + 3D Coin
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Kelompok 007 | Bitcoin Analytics",
    page_icon="₿",
    layout="wide",
    initial_sidebar_state="expanded"
)


def apply_bitcoin_theme():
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

.sidebar-brand {
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #F7B928;
    margin-bottom: 2px;
}

.sidebar-sub {
    font-size: 12px;
    color: #848E9C;
    margin-bottom: 12px;
}

[data-testid="stSidebar"] a {
    border-radius: 8px !important;
    transition: 0.2s ease !important;
}

[data-testid="stSidebar"] a:hover {
    background-color: #1E2329 !important;
}

[data-testid="stSidebar"] a[aria-current="page"] {
    background: linear-gradient(90deg, #F7931A 0%, #D4AF37 100%) !important;
}

[data-testid="stSidebar"] a[aria-current="page"] span {
    color: #0B0E11 !important;
    font-weight: 700 !important;
}

.hero {
    background: linear-gradient(135deg, #161A1E 0%, #1E2329 100%);
    padding: 34px 38px;
    border-radius: 16px;
    border: 1px solid #2B3139;
    border-left: 5px solid #F7B928;
    margin-bottom: 24px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
}

.hero-label {
    color: #F7B928;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 10px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 800;
    line-height: 1.25;
    margin-bottom: 10px;
}

.gold-text {
    color: #F7B928;
}

.hero-desc {
    color: #B7BDC6;
    font-size: 15px;
    line-height: 1.7;
    max-width: 780px;
}

.section-title {
    color: #FFFFFF;
    font-size: 20px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 4px;
}

.section-desc {
    color: #848E9C;
    font-size: 13px;
    margin-bottom: 16px;
}

.info-card {
    background-color: #161A1E;
    padding: 22px;
    border-radius: 13px;
    border: 1px solid #2B3139;
    min-height: 155px;
    transition: 0.25s ease;
    margin-bottom: 12px;
}

.info-card:hover {
    border-color: #F7B928;
    transform: translateY(-3px);
    box-shadow: 0 6px 20px rgba(247, 185, 40, 0.12);
}

.card-icon {
    font-size: 24px;
    margin-bottom: 10px;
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

[data-testid="stMetric"] {
    background-color: #161A1E;
    border: 1px solid #2B3139;
    border-left: 4px solid #F7B928;
    padding: 16px 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #848E9C !important;
}

[data-testid="stMetricValue"] {
    color: #F7B928 !important;
    font-weight: 800 !important;
}

hr {
    border-color: #2B3139;
}

.footer {
    text-align: center;
    color: #848E9C;
    font-size: 12px;
    padding: 24px 0 10px 0;
    letter-spacing: 0.5px;
}
</style>
""", unsafe_allow_html=True)


def render_3d_bitcoin_coin(height=230):
    coin_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    background: transparent;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    font-family: Arial, sans-serif;
  }

  .scene {
    width: 170px;
    height: 170px;
    perspective: 900px;
    cursor: grab;
  }

  .scene:active {
    cursor: grabbing;
  }

  .coin {
    width: 100%;
    height: 100%;
    position: relative;
    transform-style: preserve-3d;
    animation: spin3d 7s linear infinite;
  }

  .scene:hover .coin {
    animation-play-state: paused;
  }

  .face {
    position: absolute;
    width: 170px;
    height: 170px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    backface-visibility: hidden;
    box-sizing: border-box;
    background: radial-gradient(circle at 30% 30%, #FFE07D 0%, #F7B928 45%, #C88211 85%, #8A5404 100%);
    border: 6px solid #FFD55A;
    box-shadow:
      inset 0 0 16px rgba(255, 245, 190, 0.7),
      0 0 28px rgba(247, 185, 40, 0.35);
  }

  .face::before {
    content: "";
    position: absolute;
    width: 138px;
    height: 138px;
    border-radius: 50%;
    border: 2px dashed rgba(90, 50, 0, 0.45);
  }

  .front {
    transform: translateZ(10px);
  }

  .back {
    transform: rotateY(180deg) translateZ(10px);
  }

  .btc-symbol {
    font-size: 78px;
    font-weight: 900;
    color: #FFF6CC;
    text-shadow:
      0 2px 3px rgba(90, 48, 0, 0.75),
      0 0 14px rgba(255, 215, 90, 0.65);
    transform: translateY(-2px);
    user-select: none;
  }

  .rim {
    position: absolute;
    top: 0;
    left: 0;
    width: 170px;
    height: 170px;
    border-radius: 50%;
    border: 10px solid #B8730B;
    box-sizing: border-box;
    transform: translateZ(0px);
    opacity: 0.85;
  }

  @keyframes spin3d {
    0% {
      transform: rotateY(0deg) rotateX(10deg);
    }
    50% {
      transform: rotateY(180deg) rotateX(-8deg);
    }
    100% {
      transform: rotateY(360deg) rotateX(10deg);
    }
  }
</style>
</head>
<body>
  <div class="scene" id="scene" title="Arahkan kursor untuk menjeda putaran">
    <div class="coin" id="coin">
      <div class="rim"></div>
      <div class="face front"><span class="btc-symbol">₿</span></div>
      <div class="face back"><span class="btc-symbol">₿</span></div>
    </div>
  </div>

  <script>
    const scene = document.getElementById("scene");
    const coin = document.getElementById("coin");
    let isDragging = false;
    let startX = 0;
    let startY = 0;
    let rotY = 0;
    let rotX = 10;

    scene.addEventListener("mousedown", (e) => {
      isDragging = true;
      coin.style.animation = "none";
      startX = e.clientX;
      startY = e.clientY;
    });

    window.addEventListener("mousemove", (e) => {
      if (!isDragging) return;
      const dx = e.clientX - startX;
      const dy = e.clientY - startY;
      rotY += dx * 0.8;
      rotX -= dy * 0.6;
      coin.style.transform = `rotateX(${rotX}deg) rotateY(${rotY}deg)`;
      startX = e.clientX;
      startY = e.clientY;
    });

    window.addEventListener("mouseup", () => {
      if (!isDragging) return;
      isDragging = false;
      coin.style.animation = "spin3d 7s linear infinite";
    });
  </script>
</body>
</html>
"""
    components.html(coin_html, height=height, scrolling=False)


apply_bitcoin_theme()

with st.sidebar:
    st.markdown("""
<div class="sidebar-brand">₿ BITCOIN ANALYTICS</div>
<div class="sidebar-sub">Proyek Kelompok 007 • ELA6105</div>
""", unsafe_allow_html=True)
    render_3d_bitcoin_coin(height=195)
    st.markdown("---")

pages = [
    st.Page("page1.py", title="Home", icon="🏠"),
    st.Page("page2.py", title="Data", icon="🛢️"),
    st.Page("page3.py", title="Visualisasi", icon="📊"),
    st.Page("page4.py", title="Profil", icon="👤"),
]

pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

pg.run()

with st.sidebar:
    st.markdown("---")
    st.caption("Black & Gold Crypto Dashboard")
