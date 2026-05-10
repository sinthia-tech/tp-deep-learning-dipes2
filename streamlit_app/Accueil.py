import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.styles import apply_custom_styles
from utils.components import page_header, metric_card, footer, sidebar_profile
from config import PAGE_CONFIG

st.set_page_config(**PAGE_CONFIG)
apply_custom_styles()
sidebar_profile()

page_header("Deep Learning TP", "Reseaux de Neurones & Apprentissage Profond", "🧠")

st.markdown("""
<div class="custom-card" style="text-align: center;">
    <h2 style="border: none; padding: 0; margin-bottom: 1rem;">
        Bienvenue dans l'application de deploiement
    </h2>
    <p style="color: #6C7A89; font-size: 1.1rem; line-height: 1.8;">
        Cette application presente les resultats du TP de Deep Learning
        realise dans le cadre du cours d'Intelligence Artificielle 2.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1: metric_card("Modeles", "7", "🤖")
with col2: metric_card("Datasets", "2", "📊")
with col3: metric_card("Parties", "3", "📝")
with col4: metric_card("Precision", "88%", "🎯")

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="custom-card">
    <h3>📋 Pages disponibles</h3>
    <table style="width: 100%;">
        <tr><td style="padding: 1rem; font-size: 2rem;">📊</td><td style="padding: 1rem;"><strong>Exploration</strong><br><small style="color: #6C7A89;">Analyse du dataset Bank Marketing</small></td></tr>
        <tr><td style="padding: 1rem; font-size: 2rem;">🤖</td><td style="padding: 1rem;"><strong>Modeles Simples</strong><br><small style="color: #6C7A89;">DT, Random Forest, Gradient Boosting</small></td></tr>
        <tr><td style="padding: 1rem; font-size: 2rem;">🧠</td><td style="padding: 1rem;"><strong>Reseaux de Neurones</strong><br><small style="color: #6C7A89;">MLP pour prediction bancaire</small></td></tr>
        <tr><td style="padding: 1rem; font-size: 2rem;">👗</td><td style="padding: 1rem;"><strong>Deep Learning</strong><br><small style="color: #6C7A89;">Fashion MNIST Classification</small></td></tr>
        <tr><td style="padding: 1rem; font-size: 2rem;">📈</td><td style="padding: 1rem;"><strong>Comparaison</strong><br><small style="color: #6C7A89;">Benchmark des modeles</small></td></tr>
    </table>
</div>
""", unsafe_allow_html=True)

footer()