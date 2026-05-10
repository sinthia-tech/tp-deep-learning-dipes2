import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from utils.styles import apply_custom_styles
from utils.components import page_header, metric_card, footer, sidebar_profile, load_bank_dataframe
from config import PAGE_CONFIG

st.set_page_config(**PAGE_CONFIG)
apply_custom_styles()
sidebar_profile()

page_header("Exploration des Données", "Analyse exploratoire du dataset Bank Marketing", "📊")

df = load_bank_dataframe()

if df is not None:
    # Métriques rapides
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Instances", f"{len(df):,}", "📋")
    with c2:
        metric_card("Variables", str(df.shape[1]), "📊")
    with c3:
        metric_card("Numériques", str(len(df.select_dtypes(include=[np.number]).columns)), "🔢")
    with c4:
        metric_card("Catégorielles", str(len(df.select_dtypes(include=['object']).columns)), "📝")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tabs avec meilleur style
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Aperçu", "📊 Distribution", "🔍 Corrélations", "📈 Statistiques"])
    
    with tab1:
        col1, col2 = st.columns([3, 2])
        
        with col1:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("🔍 Premier aperçu des données")
            st.dataframe(df.head(10), use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("📋 Informations")
            
            # Types de données
            dtypes_df = pd.DataFrame({
                'Type': df.dtypes.value_counts().index.astype(str),
                'Nombre': df.dtypes.value_counts().values
            })
            
            fig = px.pie(dtypes_df, values='Nombre', names='Type',
                        title='Types de données',
                        color_discrete_sequence=['#1E3A5F', '#4A90D9', '#66B2FF'],
                        hole=0.5)
            fig.update_layout(height=300, template='plotly_white', showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            
            # Valeurs manquantes
            missing = df.isnull().sum().sum()
            if missing == 0:
                st.success("✅ Aucune valeur manquante")
            else:
                st.warning(f"⚠️ {missing} valeurs manquantes")
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("🎯 Variable cible : 'y'")
            
            class_counts = df['y'].value_counts()
            fig = px.pie(
                values=class_counts.values,
                names=['Non', 'Oui'],
                color_discrete_sequence=['#1E3A5F', '#4A90D9'],
                hole=0.5
            )
            fig.update_traces(textinfo='label+percent', textfont_size=14, marker=dict(line=dict(color='white', width=3)))
            fig.update_layout(height=400, template='plotly_white')
            st.plotly_chart(fig, use_container_width=True)
            
            st.info(f"""
            📊 **Distribution :**
            - **Non** : {class_counts['no']:,} ({class_counts['no']/len(df)*100:.1f}%)
            - **Oui** : {class_counts['yes']:,} ({class_counts['yes']/len(df)*100:.1f}%)
            """)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("📊 Distribution des variables numériques")
            
            num_col = st.selectbox("Choisir une variable", df.select_dtypes(include=[np.number]).columns)
            
            fig = px.histogram(df, x=num_col, color='y',
                             color_discrete_sequence=['#1E3A5F', '#4A90D9'],
                             marginal='box', opacity=0.8,
                             barmode='overlay')
            fig.update_layout(height=400, template='plotly_white')
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab3:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader("🔗 Matrice de corrélation - Variables numériques")
        
        numeric_df = df.select_dtypes(include=[np.number])
        corr = numeric_df.corr()
        
        fig = px.imshow(
            corr,
            text_auto='.2f',
            color_continuous_scale=['#F5F9FC', '#C5D5EA', '#4A90D9', '#2E5C8A', '#1E3A5F'],
            aspect='auto',
            zmin=-1,
            zmax=1
        )
        fig.update_layout(height=650, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
        
        # Fortes corrélations
        high_corr = []
        for i in range(len(corr.columns)):
            for j in range(i+1, len(corr.columns)):
                if abs(corr.iloc[i, j]) > 0.7:
                    high_corr.append((corr.columns[i], corr.columns[j], corr.iloc[i, j]))
        
        if high_corr:
            st.warning("🔴 **Fortes corrélations détectées (|r| > 0.7) :**")
            for v1, v2, c in high_corr:
                st.write(f"• `{v1}` ↔ `{v2}` : **{c:.3f}**")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab4:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.subheader("📈 Statistiques descriptives")
        
        st.dataframe(
            df.describe().style.background_gradient(cmap='Blues'),
            use_container_width=True
        )
        st.markdown('</div>', unsafe_allow_html=True)

footer()