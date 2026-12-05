"""Point Bloom: 3D flowers made of points and lines, served with Streamlit."""
from pathlib import Path

import streamlit as st

PAGE = Path(__file__).parent / "point_bloom.html"

st.set_page_config(page_title="Point Bloom", page_icon="🌸", layout="wide")

# Make the flower page fill the whole window, without Streamlit's header and padding.
st.html(
    """
    <style>
      .stApp { background: #000; }
      header[data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none; }
      [data-testid="stMain"] { overflow: hidden; }
      [data-testid="stMainBlockContainer"] { padding: 0; max-width: 100%; }
      [data-testid="stMain"] iframe {
        display: block; width: 100%; border: 0;
        height: 100vh !important; height: 100dvh !important;
      }
    </style>
    """
)

st.iframe(PAGE, height=720)
