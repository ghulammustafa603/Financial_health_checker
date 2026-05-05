import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import os

# Page Configuration
st.set_page_config(page_title="KSE 100 Ratio Terminal", layout="wide")

# Premium Dark Theme CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    .main { 
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); 
        color: #f8fafc; 
    }
    
    /* Vibrant Metric Boxes */
    [data-testid="stMetric"] {
        background: rgba(30, 41, 59, 0.7) !important;
        border: 1px solid rgba(56, 189, 248, 0.2) !important;
        border-radius: 20px !important;
        padding: 25px !important;
        backdrop-filter: blur(15px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    [data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        letter-spacing: 0.05em;
    }
    
    [data-testid="stMetricValue"] {
        color: #38bdf8 !important;
        font-weight: 800 !important;
        font-size: 2.8rem !important;
        text-shadow: 0 0 20px rgba(56, 189, 248, 0.3);
    }
    
    .status-box {
        padding: 40px; border-radius: 24px; text-align: center; 
        font-size: 52px; font-weight: 900; margin-bottom: 30px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        text-transform: uppercase;
        letter-spacing: 0.15em;
    }
    
    .status-healthy { background: linear-gradient(135deg, rgba(34, 197, 94, 0.3), rgba(34, 197, 94, 0.1)); color: #4ade80; border: 2px solid #4ade80; }
    .status-watch { background: linear-gradient(135deg, rgba(234, 179, 8, 0.3), rgba(234, 179, 8, 0.1)); color: #facc15; border: 2px solid #facc15; }
    .status-distressed { background: linear-gradient(135deg, rgba(239, 68, 68, 0.4), rgba(239, 68, 68, 0.1)); color: #f87171; border: 2px solid #f87171; }
    
    /* Tabs Customization */
    .stTabs [data-baseweb="tab-list"] { gap: 15px; }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: #1e293b;
        border-radius: 10px;
        color: #94a3b8;
        padding: 0 25px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #38bdf8 !important;
        color: #0f172a !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Load Artifacts
@st.cache_resource
def load_ratio_pipeline():
    if all(os.path.exists(f) for f in ["ratio_model.pkl", "ratio_label_encoder.pkl", "ratio_imputer.pkl", "ratio_feature_list.pkl"]):
        return {
            "model": joblib.load("ratio_model.pkl"),
            "le": joblib.load("ratio_label_encoder.pkl"),
            "imputer": joblib.load("ratio_imputer.pkl"),
            "features": joblib.load("ratio_feature_list.pkl")
        }
    return None

@st.cache_data
def load_ratio_data():
    if os.path.exists("engineered_ratios.csv"):
        return pd.read_csv("engineered_ratios.csv")
    return None

pipe = load_ratio_pipeline()
df = load_ratio_data()

st.title("🛡️ KSE 100 Ratio-Based Financial AI")
st.markdown("---")

if df is None or pipe is None:
    st.info("System Ready. Please execute the pipeline to generate live ratio data and train the model.")
    st.code("python data_fetcher.py\npython ratio_engine.py\npython model_trainer.py")
    st.stop()

# Sidebar Selection
st.sidebar.header("🔍 Selection")
ticker = st.sidebar.selectbox("Ticker Symbol", sorted(df['Ticker'].unique()))
year = st.sidebar.select_slider("Fiscal Year", options=sorted(df['Year'].unique()))

# Filter Data
company_df = df[df['Ticker'] == ticker].sort_values("Year")
selected_row = company_df[company_df['Year'] == year]

if selected_row.empty:
    st.error(f"No data available for {ticker} in {year}.")
    st.stop()

latest_data = selected_row.iloc[0]

# MAIN UI - SECTION 1: Prediction
st.header(f"⚖️ Health Assessment: {ticker} ({year})")
col1, col2 = st.columns([1, 2])

with col1:
    # Model Prediction
    input_data = pd.DataFrame([latest_data[pipe['features']]])
    input_imputed = pipe['imputer'].transform(input_data)
    pred_idx = pipe['model'].predict(input_imputed)[0]
    prediction = pipe['le'].inverse_transform([pred_idx])[0]
    
    css = "status-healthy" if "HEALTHY" in prediction else "status-watch" if "WATCH" in prediction else "status-distressed"
    st.markdown(f'<div class="status-box {css}">{prediction}</div>', unsafe_allow_html=True)

with col2:
    st.subheader("Key Ratio Insights")
    m1, m2, m3 = st.columns(3)
    m1.metric("ROE", f"{latest_data['ROE']:.2%}")
    m2.metric("Current Ratio", f"{latest_data['Current Ratio']:.2f}x")
    m3.metric("Debt/Equity", f"{latest_data['Debt/Equity']:.2f}")

st.markdown("---")

# SECTION 2: Categorized Ratios
st.header("📊 19 Factor Ratio Breakdown")
cats = {
    "Profitability": ['Gross Margin', 'EBIT Margin', 'EBITDA Margin', 'NI Margin', 'ROA', 'ROE'],
    "Liquidity": ['Current Ratio', 'Quick Ratio', 'Cash Ratio'],
    "Solvency": ['Debt/Equity', 'Debt/Assets', 'Int Coverage', 'Net Debt/EBITDA'],
    "Efficiency": ['Asset Turnover', 'Inventory Turnover', 'Receivables Turnover'],
    "Valuation": ['P/E Ratio', 'P/B Ratio', 'EV/EBITDA']
}

tabs = st.tabs(list(cats.keys()))
for i, (cat, r_cols) in enumerate(cats.items()):
    with tabs[i]:
        st.dataframe(selected_row[r_cols].T.rename(columns={selected_row.index[0]: 'Value'}), use_container_width=True)

st.markdown("---")

# SECTION 3: Historical Trends (2020-2025)
st.header(f"📈 5-Year Trend Analysis (2020 - {df['Year'].max()})")
t1, t2 = st.columns(2)
with t1:
    st.plotly_chart(px.line(company_df, x="Year", y=["ROE", "ROA"], title="Profitability Trends", markers=True, template="plotly_dark"), use_container_width=True)
with t2:
    st.plotly_chart(px.line(company_df, x="Year", y=["Debt/Equity", "Current Ratio"], title="Leverage & Liquidity Trends", markers=True, template="plotly_dark"), use_container_width=True)

# Data Table
with st.expander("🔍 View Raw Ratio Table"):
    st.dataframe(company_df, use_container_width=True)
