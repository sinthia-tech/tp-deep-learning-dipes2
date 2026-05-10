import streamlit as st
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models_saved")
DATA_DIR = os.path.join(BASE_DIR, "data")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
BANK_DATA_PATH = os.path.join(DATA_DIR, "bank-additional.csv")
FASHION_MNIST_DIR = os.path.join(DATA_DIR, "fashion_mnist")

PAGE_CONFIG = {
    "page_title": "Deep Learning TP - DIPES 2",
    "page_icon": "🧠",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

COLORS = {
    "primary": "#1E3A5F",
    "primary_light": "#2E5C8A",
    "secondary": "#4A90D9",
    "accent": "#66B2FF",
    "success": "#27AE60",
    "warning": "#F39C12",
    "error": "#E74C3C",
    "background": "#F5F9FC",
    "card": "#FFFFFF",
    "text": "#1A1A2E",
    "text_light": "#6C7A89",
    "border": "#E0E7F0"
}

FASHION_CLASSES = [
    'T-shirt/top', 'Pantalon', 'Pull', 'Robe', 'Manteau',
    'Sandale', 'Chemise', 'Sneaker', 'Sac', 'Bottine'
]