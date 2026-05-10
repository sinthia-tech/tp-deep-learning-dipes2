# ============================================
# 🤖 MODÈLES SIMPLES
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
import plotly.graph_objects as go
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from utils.styles import apply_custom_styles
from utils.components import (page_header, metric_card, footer, sidebar_profile,
                               load_model, load_data, plot_confusion_matrix_plotly)
from config import PAGE_CONFIG, FASHION_CLASSES

st.set_page_config(**PAGE_CONFIG)
apply_custom_styles()
sidebar_profile()

page_header("Modèles Classiques", "Arbre de décision, Random Forest, Gradient Boosting", "🤖")

# Chargement
X_test = load_data("X_test")
y_test = load_data("y_test")

if X_test is not None and y_test is not None:
    model_option = st.selectbox("Choisir un modèle", 
                                 ["Arbre de décision", "Random Forest", "Gradient Boosting"])
    
    model_map = {
        "Arbre de décision": "best_decision_tree",
        "Random Forest": "best_random_forest",
        "Gradient Boosting": "best_gradient_boosting"
    }
    
    model = load_model(model_map[model_option])
    
    if model is not None:
        y_pred = model.predict(X_test)
        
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
            if hasattr(model, 'predict_proba'):
                auc = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])
                metric_card("AUC-ROC", f"{auc:.3f}", "📈")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["Matrice de confusion", "Importance des variables"])
        
        with tab1:
            fig = plot_confusion_matrix_plotly(y_test, y_pred, labels=['Non', 'Oui'])
            st.plotly_chart(fig, use_container_width=True)
        
        with tab2:
            if hasattr(model, 'feature_importances_'):
                feature_names = load_data("feature_names")
                if feature_names is not None:
                    importances = pd.DataFrame({
                        'Variable': feature_names,
                        'Importance': model.feature_importances_
                    }).sort_values('Importance', ascending=False).head(15)
                    
                    fig = go.Figure(go.Bar(
                        x=importances['Importance'],
                        y=importances['Variable'],
                        orientation='h',
                        marker_color='#6C5CE7'
                    ))
                    fig.update_layout(height=500, title="Top 15 - Importance des variables")
                    st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("⚠️ Modèle non trouvé. Exécutez d'abord le notebook 1.")

footer()