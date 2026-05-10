# ============================================
# 📈 COMPARAISON DES MODÈLES
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
import plotly.graph_objects as go
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, roc_curve, auc

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from utils.styles import apply_custom_styles
from utils.components import page_header, metric_card, footer, sidebar_profile, load_model, load_data
from config import PAGE_CONFIG

st.set_page_config(**PAGE_CONFIG)
apply_custom_styles()
sidebar_profile()

page_header("Comparaison des Modèles", "Benchmark complet", "📈")

X_test = load_data("X_test")
y_test = load_data("y_test")
scaler = load_model("scaler")

if X_test is not None and y_test is not None:
    X_test_scaled = scaler.transform(X_test) if scaler is not None else X_test
    
    models_info = {
        "Arbre de décision": ("best_decision_tree", X_test),
        "Random Forest": ("best_random_forest", X_test),
        "Gradient Boosting": ("best_gradient_boosting", X_test),
        "Réseau de neurones": ("telemarketing", X_test_scaled)
    }
    
    results = []
    
    for name, (model_file, X_data) in models_info.items():
        model = load_model(model_file)
        if model is not None:
            y_pred = model.predict(X_data)
            y_proba = model.predict_proba(X_data)[:, 1] if hasattr(model, 'predict_proba') else None
            
            results.append({
                'Modèle': name,
                'Accuracy': accuracy_score(y_test, y_pred),
                'Precision': precision_score(y_test, y_pred, zero_division=0),
                'Recall': recall_score(y_test, y_pred, zero_division=0),
                'F1-Score': f1_score(y_test, y_pred, zero_division=0),
                'AUC-ROC': roc_auc_score(y_test, y_proba) if y_proba is not None else 0
            })
    
    if results:
        df_results = pd.DataFrame(results).set_index('Modèle')
        
        st.subheader("📊 Tableau comparatif")
        st.dataframe(df_results.style.background_gradient(cmap='RdYlGn', axis=0), 
                     use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Graphique radar
        st.subheader("📊 Graphique comparatif")
        
        fig = go.Figure()
        for model_name in df_results.index:
            fig.add_trace(go.Scatterpolar(
                r=df_results.loc[model_name].values,
                theta=df_results.columns,
                fill='toself',
                name=model_name
            ))
        
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
            showlegend=True,
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Courbes ROC
        st.subheader("📈 Courbes ROC")
        
        fig_roc = go.Figure()
        colors = ['#6C5CE7', '#A8E6CF', '#FF6B6B', '#FDCB6E']
        
        for i, (name, (model_file, X_data)) in enumerate(models_info.items()):
            model = load_model(model_file)
            if model is not None and hasattr(model, 'predict_proba'):
                y_proba = model.predict_proba(X_data)[:, 1]
                fpr, tpr, _ = roc_curve(y_test, y_proba)
                roc_auc = auc(fpr, tpr)
                
                fig_roc.add_trace(go.Scatter(
                    x=fpr, y=tpr,
                    name=f'{name} (AUC={roc_auc:.3f})',
                    line=dict(color=colors[i % len(colors)], width=2)
                ))
        
        fig_roc.add_trace(go.Scatter(
            x=[0, 1], y=[0, 1],
            name='Aléatoire',
            line=dict(dash='dash', color='grey')
        ))
        
        fig_roc.update_layout(
            xaxis_title='Taux de Faux Positifs',
            yaxis_title='Taux de Vrais Positifs',
            height=500
        )
        st.plotly_chart(fig_roc, use_container_width=True)
        
        # Meilleur modèle
        best_model = df_results['F1-Score'].idxmax()
        best_f1 = df_results.loc[best_model, 'F1-Score']
        
        st.markdown(f"""
        <div class="custom-card" style="text-align: center;">
            <h3>🏆 Meilleur modèle</h3>
            <p style="font-size: 1.5rem; color: #A8E6CF;">{best_model}</p>
            <p style="font-size: 2rem; font-weight: 800;">F1-Score : {best_f1:.3f}</p>
        </div>
        """, unsafe_allow_html=True)
    
    else:
        st.warning("⚠️ Aucun modèle trouvé. Exécutez d'abord les notebooks.")

footer()