"""
app.py — Entry point for CreditWise.
 
Imports:
  model.py  ← loads data, trains models, runs predictions
  ui.py     ← renders all pages and sidebar
"""
 
import streamlit as st
import model   # ← links to model.py
import ui      # ← links to ui.py
 
# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CreditWise – Loan Approval",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded",
)
# ── Load data & train models (cached) ────────────────────────────────────────
state = model.load_and_train()
 
# ── Inject shared CSS ────────────────────────────────────────────────────────
ui.inject_css()
 
# ── Render sidebar, get selected page ────────────────────────────────────────
page = ui.render_sidebar(state)
 
# ── Route to the correct page ────────────────────────────────────────────────
if   page == "🏠 Overview":         ui.page_overview(state)
elif page == "🔮 Predict Loan":     ui.page_predict(state)
elif page == "📊 EDA & Insights":   ui.page_eda(state)
elif page == "🤖 Model Comparison": ui.page_models(state)
