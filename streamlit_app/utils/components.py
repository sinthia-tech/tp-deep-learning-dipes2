import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from sklearn.metrics import confusion_matrix
import joblib
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import COLORS, MODELS_DIR, PROCESSED_DIR, BANK_DATA_PATH

def load_model(model_name):
    model_files = {
        "best_decision_tree": "best_decision_tree.pkl",
        "best_random_forest": "best_random_forest.pkl",
        "best_gradient_boosting": "best_gradient_boosting.pkl",
        "telemarketing": "telemarketing.pkl",
        "bank-tel": "bank-tel.pkl",
        "scaler": "scaler.pkl"
    }
    filename = model_files.get(model_name, f"{model_name}.pkl")
    filepath = os.path.join(MODELS_DIR, filename)
    if os.path.exists(filepath):
        return joblib.load(filepath)
    else:
        st.warning(f"Modele '{model_name}' non trouve")
        return None

def load_data(data_name):
    filepath = os.path.join(PROCESSED_DIR, f"{data_name}.pkl")
    if os.path.exists(filepath):
        return joblib.load(filepath)
    else:
        st.warning(f"Donnees '{data_name}' non trouvees")
        return None

def load_bank_dataframe():
    if os.path.exists(BANK_DATA_PATH):
        return pd.read_csv(BANK_DATA_PATH, sep=';')
    else:
        st.error(f"Fichier non trouve : {BANK_DATA_PATH}")
        return None

def page_header(title, subtitle=None, icon="📊"):
    st.markdown(f"""
    <div class="animate-in" style="text-align: center; padding: 3rem 0 2rem 0;">
        <div style="font-size: 3.5rem; margin-bottom: 0.5rem;">{icon}</div>
        <h1 style="margin-bottom: 0.25rem;">{title}</h1>
        {f'<p style="color: #6C7A89; font-size: 1.15rem; font-weight: 400; margin-top: 0.5rem;">{subtitle}</p>' if subtitle else ''}
    </div>
    <hr style="margin: 0 0 2.5rem 0;">
    """, unsafe_allow_html=True)

def metric_card(label, value, icon="📊"):
    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 2rem; margin-bottom: 0.8rem;">{icon}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)

def footer():
    st.markdown("""
    <div class="footer">
        <p style="margin-bottom: 0.25rem; font-weight: 600; color: #1E3A5F;">DIPES 2 - 4eme annee (S2)</p>
        <p style="margin-bottom: 0.25rem;">Intelligence Artificielle 2 : Deep Learning</p>
        <p>2025-2026 Stephane C. K. TEKOUABOU (PhD & Ing.)</p>
    </div>
    """, unsafe_allow_html=True)

def sidebar_profile():
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <div style="
                width: 80px; height: 80px;
                background: linear-gradient(135deg, #1E3A5F, #4A90D9);
                border-radius: 20px;
                display: flex; align-items: center; justify-content: center;
                margin: 0 auto 1rem auto;
                font-size: 2.5rem;
                box-shadow: 0 8px 25px rgba(30, 58, 95, 0.2);
            ">🧠</div>
            <h3 style="margin: 0.5rem 0 0.25rem 0; color: #1E3A5F !important; font-weight: 700;">Deep Learning TP</h3>
            <p style="color: #6C7A89; font-size: 0.9rem; margin: 0;">DIPES 2 - 2025-2026</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("---")

def plot_confusion_matrix_plotly(y_true, y_pred, labels=None, title="Matrice de Confusion"):
    """Matrice de confusion interactive - CORRIGEE"""
    cm = confusion_matrix(y_true, y_pred)
    
    fig = go.Figure(data=go.Heatmap(
        z=cm,
        x=labels or list(range(cm.shape[1])),
        y=labels or list(range(cm.shape[0])),
        text=cm,
        texttemplate='%{text}',
        textfont={"size": 16, "color": "white", "family": "Inter"},
        colorscale=[[0, '#C5D5EA'], [0.5, '#4A90D9'], [1, '#1E3A5F']],
        showscale=True,
        colorbar=dict(
            title=dict(text="Nombre", font=dict(color='#1E3A5F')),
            tickfont=dict(color='#1E3A5F')
        )
    ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color='#1E3A5F', family='Inter')),
        xaxis_title="Predit",
        yaxis_title="Reel",
        height=500,
        template='plotly_white',
        font=dict(color='#1E3A5F', family='Inter')
    )
    
    return fig