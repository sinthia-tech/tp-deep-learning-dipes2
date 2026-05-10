# ============================================
# 🧠 RÉSEAUX DE NEURONES
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from utils.styles import apply_custom_styles
from utils.components import (page_header, metric_card, footer, sidebar_profile,
                               load_model, load_data, plot_confusion_matrix_plotly)
from config import PAGE_CONFIG

st.set_page_config(**PAGE_CONFIG)
apply_custom_styles()
sidebar_profile()

page_header("Réseaux de Neurones", "Prédiction de souscription bancaire", "🧠")

X_test = load_data("X_test")
y_test = load_data("y_test")
scaler = load_model("scaler")

if X_test is not None and y_test is not None and scaler is not None:
    X_test_scaled = scaler.transform(X_test)
    
    model = load_model("telemarketing")
    
    if model is not None:
        y_pred = model.predict(X_test_scaled)
        y_proba = model.predict_proba(X_test_scaled)[:, 1]
        
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            metric_card("Accuracy", f"{accuracy_score(y_test, y_pred):.3f}", "🎯")
        with c2:
            metric_card("Precision", f"{precision_score(y_test, y_pred, zero_division=0):.3f}", "✅")
        with c3:
            metric_card("Recall", f"{recall_score(y_test, y_pred, zero_division=0):.3f}", "🔄")
        with c4:
            metric_card("F1-Score", f"{f1_score(y_test, y_pred, zero_division=0):.3f}", "📊")
        with c5:
            metric_card("AUC-ROC", f"{roc_auc_score(y_test, y_proba):.3f}", "📈")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.info(f"🧠 Architecture : {model.hidden_layer_sizes}")
        st.info(f"📊 Itérations : {model.n_iter_}")
        
        fig = plot_confusion_matrix_plotly(y_test, y_pred, labels=['Non', 'Oui'])
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("⚠️ Modèle non trouvé. Exécutez d'abord le notebook 2.")
else:
    st.warning("⚠️ Données non trouvées.")

footer()