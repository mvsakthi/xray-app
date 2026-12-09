"""Chest X-ray pneumonia demo: a teaching app for the AI for Healthcare and Industry session.

Not a medical device. Not for clinical use.
"""
from pathlib import Path

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

MODEL_FILE = "pneumonia_cnn.keras"
SAMPLES = Path("samples")

st.set_page_config(page_title="Chest X-ray demo", page_icon="🩻", layout="centered")
st.title("Chest X-ray pneumonia demo")
st.caption("Teaching demo trained on PneumoniaMNIST (64 × 64 pixels). Not for clinical use. "
           "Do not upload real patient images.")


@st.cache_resource
def load_model():
    return tf.keras.models.load_model(MODEL_FILE)


def prepare(img):
    """Exactly the preparation used in the notebook: grey, 64 x 64, divided by 255."""
    img = img.convert("L").resize((64, 64))
    return np.asarray(img, "float32")[None, ..., None] / 255


source = st.radio("Image", ["Upload my own", "Use a sample"], horizontal=True)
img = None
if source == "Upload my own":
    up = st.file_uploader("Chest X-ray (PNG or JPG)", ["png", "jpg", "jpeg"])
    if up:
        img = Image.open(up)
else:
    files = sorted(SAMPLES.glob("*.png")) if SAMPLES.exists() else []
    if files:
        choice = st.selectbox("Sample image", files, format_func=lambda p: p.stem)
        img = Image.open(choice)
    else:
        st.info("No samples folder found. Upload samples.zip from the notebook, unzipped, as a folder named samples.")

if img is not None:
    left, right = st.columns([1, 1])
    left.image(img.convert("L"), caption="Input", width=256)
    p = float(load_model().predict(prepare(img), verbose=0)[0, 0])
    t = right.slider("Alarm threshold", 0.05, 0.95, 0.50, 0.05,
                     help="Game 3: the people who carry the cost of mistakes should choose this.")
    right.metric("Pneumonia score", f"{p:.2f}")
    if p >= t:
        right.error("Flag for review by a radiologist")
    else:
        right.success("Routine queue")
    right.progress(min(max(p, 0.0), 1.0))
