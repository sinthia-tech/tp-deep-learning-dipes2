import streamlit as st

def apply_custom_styles():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
        
        * { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }
        
        /* Fond principal */
        .stApp {
            background: linear-gradient(180deg, #F8FAFB 0%, #F0F4F8 50%, #FFFFFF 100%);
        }
        
        .main { padding: 2rem 3rem; }
        
        /* Sidebar */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #FFFFFF 0%, #F5F8FA 100%);
            border-right: 1px solid #E2E8F0;
            box-shadow: 2px 0 20px rgba(0, 0, 0, 0.03);
        }
        
        /* Titres */
        h1 {
            color: #1A365D !important;
            font-weight: 800 !important;
            font-size: 2.5rem !important;
            letter-spacing: -0.5px;
        }
        
        h2 {
            color: #1E3A5F !important;
            font-weight: 700 !important;
            font-size: 1.6rem !important;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #E8EEF4;
        }
        
        h3 {
            color: #2C5282 !important;
            font-weight: 600 !important;
        }
        
        /* Cartes */
        .custom-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 2rem;
            margin: 1.5rem 0;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04), 0 1px 2px rgba(0, 0, 0, 0.06);
            transition: all 0.2s ease;
        }
        
        .custom-card:hover {
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05), 0 10px 15px rgba(0, 0, 0, 0.03);
            border-color: #CBD5E0;
        }
        
        /* Métriques */
        .metric-card {
            background: #FFFFFF;
            border-radius: 16px;
            padding: 1.8rem 1.5rem;
            text-align: center;
            border: 1px solid #E2E8F0;
            box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
            transition: all 0.2s ease;
        }
        
        .metric-card:hover {
            border-color: #4A90D9;
            box-shadow: 0 4px 12px rgba(74, 144, 217, 0.1);
            transform: translateY(-2px);
        }
        
        .metric-value {
            font-size: 2.2rem;
            font-weight: 800;
            color: #1A365D;
            line-height: 1.2;
        }
        
        .metric-label {
            font-size: 0.8rem;
            color: #718096;
            margin-top: 0.5rem;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            font-weight: 600;
        }
        
        /* Boutons */
        .stButton > button {
            background: #1E3A5F;
            border: none;
            border-radius: 10px;
            color: white !important;
            font-weight: 600;
            padding: 0.65rem 1.8rem;
            transition: all 0.2s ease;
        }
        
        .stButton > button:hover {
            background: #2E5C8A;
            box-shadow: 0 4px 12px rgba(30, 58, 95, 0.25);
        }
        
        /* Selectbox */
        .stSelectbox > div > div {
            background: white !important;
            border: 1.5px solid #E2E8F0 !important;
            border-radius: 10px !important;
        }
        
        .stSelectbox > div > div:focus-within {
            border-color: #4A90D9 !important;
            box-shadow: 0 0 0 3px rgba(74, 144, 217, 0.1);
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            border-bottom: 2px solid #E2E8F0;
            padding-bottom: 0;
        }
        
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px 10px 0 0;
            padding: 0.7rem 1.5rem;
            color: #718096;
            font-weight: 500;
        }
        
        .stTabs [aria-selected="true"] {
            background: white;
            color: #1A365D;
            border: 1px solid #E2E8F0;
            border-bottom: 2px solid white;
            font-weight: 600;
        }
        
        /* Dataframe */
        .stDataFrame {
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid #E2E8F0;
        }
        
        /* Alertes */
        .stAlert {
            border-radius: 12px;
            border: none;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            padding: 2.5rem;
            color: #A0AEC0;
            font-size: 0.85rem;
            border-top: 1px solid #E2E8F0;
            margin-top: 4rem;
            background: white;
            border-radius: 16px;
        }
        
        /* Animations */
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .animate-in { animation: fadeInUp 0.5s ease-out; }
        
        /* Scrollbar */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #F8FAFB; }
        ::-webkit-scrollbar-thumb { background: #CBD5E0; border-radius: 10px; }
        ::-webkit-scrollbar-thumb:hover { background: #A0AEC0; }
        
        /* Code */
        code {
            background: #F0F4F8;
            border-radius: 6px;
            padding: 0.2rem 0.6rem;
            color: #1E3A5F;
            border: 1px solid #E2E8F0;
        }
        
        hr {
            border: none;
            height: 1px;
            background: linear-gradient(90deg, transparent, #E2E8F0, transparent);
            margin: 2rem 0;
        }
    </style>
    """, unsafe_allow_html=True)