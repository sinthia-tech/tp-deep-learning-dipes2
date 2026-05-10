import streamlit as st
import numpy as np
import pandas as pd  # ← AJOUTÉ
import sys
import os
import plotly.graph_objects as go
from sklearn.metrics import accuracy_score, classification_report

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from utils.styles import apply_custom_styles
from utils.components import (page_header, metric_card, footer, sidebar_profile,
                               load_model, plot_confusion_matrix_plotly)
from config import PAGE_CONFIG, FASHION_CLASSES, FASHION_MNIST_DIR

st.set_page_config(**PAGE_CONFIG)
apply_custom_styles()
sidebar_profile()

page_header("Deep Learning", "Classification d'images - Fashion MNIST", "👗")

st.markdown("""
<div class="custom-card">
    <p style="font-size: 1.1rem; color: #2E5C8A;">
        📸 <strong>Fashion MNIST</strong> : 70 000 images 28×28 pixels en 10 catégories de vêtements.
        Modèle entraîné avec scikit-learn (MLPClassifier).
    </p>
</div>
""", unsafe_allow_html=True)

# Chargement des données
@st.cache_data
def load_fashion_mnist_test():
    import gzip, struct
    
    def load_idx(filename):
        with gzip.open(filename, 'rb') as f:
            zero, data_type, dims = struct.unpack('>HBB', f.read(4))
            shape = tuple(struct.unpack('>I', f.read(4))[0] for _ in range(dims))
            return np.frombuffer(f.read(), dtype=np.uint8).reshape(shape)
    
    X_test = load_idx(os.path.join(FASHION_MNIST_DIR, 't10k-images-idx3-ubyte.gz'))
    y_test = load_idx(os.path.join(FASHION_MNIST_DIR, 't10k-labels-idx1-ubyte.gz'))
    return X_test, y_test

try:
    X_test_img, y_test = load_fashion_mnist_test()
    X_test_flat = X_test_img.reshape(X_test_img.shape[0], -1).astype('float32') / 255.0
    
    model = load_model("bank-tel")
    
    if model is not None:
        y_pred = model.predict(X_test_flat)
        acc = accuracy_score(y_test, y_pred)
        
        # Métrique principale
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            metric_card("Accuracy Globale", f"{acc:.1%}", "🎯")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Tabs
        tab1, tab2, tab3 = st.tabs(["🖼️ Exemples", "📊 Matrice de confusion", "📋 Rapport détaillé"])
        
        with tab1:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("Exemples de prédictions aléatoires")
            
            n_examples = st.slider("Nombre d'exemples", 5, 25, 10)
            
            cols = st.columns(5)
            for i in range(min(n_examples, 25)):
                idx = np.random.randint(0, len(X_test_img))
                col = cols[i % 5]
                with col:
                    vrai = FASHION_CLASSES[y_test[idx]]
                    predit = FASHION_CLASSES[y_pred[idx]]
                    correct = vrai == predit
                    
                    border_color = "#27AE60" if correct else "#E74C3C"
                    emoji = "✅" if correct else "❌"
                    
                    st.markdown(f"""
                    <div style="
                        border: 2px solid {border_color};
                        border-radius: 12px;
                        padding: 0.5rem;
                        text-align: center;
                        background: white;
                    ">
                        <p style="font-size: 0.7rem; font-weight: 600; color: #1E3A5F;">Vrai: {vrai}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    col.image(X_test_img[idx], width=80, caption=f"{emoji} Prédit: {predit}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        with tab2:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("Matrice de confusion")
            fig = plot_confusion_matrix_plotly(y_test, y_pred, labels=FASHION_CLASSES)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with tab3:
            st.markdown('<div class="custom-card">', unsafe_allow_html=True)
            st.subheader("Rapport de classification")
            report = classification_report(y_test, y_pred, target_names=FASHION_CLASSES, output_dict=True)
            df_report = pd.DataFrame(report).transpose()
            df_report = df_report[['precision', 'recall', 'f1-score', 'support']]
            df_report = df_report.round(3)
            
            st.dataframe(
                df_report.style.background_gradient(cmap='Blues', subset=['precision', 'recall', 'f1-score']),
                use_container_width=True,
                height=500
            )
            st.markdown('</div>', unsafe_allow_html=True)
        
    else:
        st.warning("⚠️ Modele 'bank-tel.pkl' non trouve. Executez d'abord le notebook 3.")
        st.info("Verifiez que le fichier est dans models_saved/")

except Exception as e:
    st.error(f"❌ Erreur : {e}")
    st.info(f"Verifiez que les fichiers Fashion MNIST sont dans : {FASHION_MNIST_DIR}")

footer()