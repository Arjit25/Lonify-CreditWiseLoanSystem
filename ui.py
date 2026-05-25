"""
ui.py — CreditWise UI
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import model

plt.rcParams.update({
    "figure.facecolor": "#ffffff",
    "axes.facecolor":   "#f8fafc",
    "axes.edgecolor":   "#cbd5e1",
    "axes.labelcolor":  "#1e293b",
    "xtick.color":      "#1e293b",
    "ytick.color":      "#1e293b",
    "text.color":       "#1e293b",
    "legend.facecolor": "#ffffff",
    "legend.edgecolor": "#e2e8f0",
    "legend.labelcolor":"#1e293b",
    "grid.color":       "#e2e8f0",
})


def inject_css():
    st.markdown("""
    <style>

    /* ── Page background ── */
    html, body,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"],
    .block-container {
        background-color: #f0f2f6 !important;
        color: #1a1a1a !important;
    }

    /* ── All text dark ── */
    p, span, div, li, td, th, label, strong, b {
        color: #1a1a1a !important;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #0f172a !important;
    }

    /* ── Sidebar background ── */
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] > div {
        background-color: #1e293b !important;
    }
    [data-testid="stSidebar"] * {
        color: #f1f5f9 !important;
    }
    /* ── Sidebar toggle button ── */
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="collapsedControl"] button,
    [data-testid="stSidebarCollapseButton"],
    [data-testid="collapsedControl"],
    button[data-testid="baseButton-headerNoPadding"],
    button[kind="headerNoPadding"],
    header button,
    [data-testid="stHeader"] button {
        background-color: #1e40af !important;
        border-radius: 8px !important;
        border: none !important;
        opacity: 1 !important;
    }
    [data-testid="stSidebarCollapseButton"] svg,
    [data-testid="collapsedControl"] svg,
    header button svg,
    [data-testid="stHeader"] button svg {
        fill: #ffffff !important;
        color: #ffffff !important;
        stroke: #ffffff !important;
    }
    
    /* ── Hide dataframe floating toolbar completely ── */
    [data-testid="stElementToolbarButton"],
    [data-testid="stElementToolbar"],
    .stElementToolbar,
    [data-testid="StyledFullScreenButton"],
    button[title="View fullscreen"],
    button[title="Search"],
    button[title="Download as CSV"] {
        display: none !important;
        visibility: hidden !important;
    }

    /* ── Dataframe light theme ── */
    [data-testid="stDataFrame"] > div {
        background-color: #ffffff !important;
        border-radius: 10px !important;
        border: 1px solid #e2e8f0 !important;
        overflow: hidden !important;
    }
    [data-testid="stDataFrame"] iframe {
        background-color: #ffffff !important;
    }
    /* Table header */
    [data-testid="stDataFrame"] th,
    [data-testid="stDataFrame"] [role="columnheader"] {
        background-color: #eff6ff !important;
        color: #1e40af !important;
        font-weight: 700 !important;
        border-bottom: 2px solid #bfdbfe !important;
    }
    /* Table rows */
    [data-testid="stDataFrame"] td,
    [data-testid="stDataFrame"] [role="gridcell"] {
        background-color: #ffffff !important;
        color: #1a1a1a !important;
        border-bottom: 1px solid #f1f5f9 !important;
    }
    [data-testid="stDataFrame"] tr:hover td {
        background-color: #f8fafc !important;
    }

    /* ── Fix dropdown ── */
    div[data-baseweb="select"] > div,
    div[data-baseweb="select"] div,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input {
        background-color: #ffffff !important;
        color: #1a1a1a !important;
        border-color: #94a3b8 !important;
    }
    div[data-baseweb="popover"] *,
    ul[role="listbox"], ul[role="listbox"] li,
    li[role="option"], li[role="option"] div, li[role="option"] span {
        background-color: #ffffff !important;
        color: #1a1a1a !important;
    }
    li[role="option"]:hover,
    li[role="option"]:hover div,
    li[role="option"]:hover span {
        background-color: #eff6ff !important;
        color: #1e40af !important;
    }

    /* ── Number input ── */
    input[type="number"],
    [data-testid="stNumberInput"] input {
        background-color: #ffffff !important;
        color: #1a1a1a !important;
        border: 1.5px solid #94a3b8 !important;
        border-radius: 8px !important;
    }
    [data-testid="stNumberInput"] button {
        background-color: #e2e8f0 !important;
        color: #1a1a1a !important;
    }

    /* ── Slider ── */
    [data-testid="stSlider"] span {
        color: #1e40af !important;
        font-weight: 700 !important;
    }

    /* ── Form labels ── */
    [data-testid="stSelectbox"] label,
    [data-testid="stNumberInput"] label,
    [data-testid="stSlider"] label {
        color: #1a1a1a !important;
        font-weight: 600 !important;
    }

    /* ── Form box ── */
    [data-testid="stForm"] {
        background: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 14px !important;
        padding: 20px !important;
    }

    /* ── Submit button ── */
    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, #1e40af, #7c3aed) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        border: none !important;
        border-radius: 10px !important;
        width: 100% !important;
    }

    /* ── Header banner ── */
    .cw-header {
        background: linear-gradient(135deg, #1e40af, #7c3aed);
        padding: 28px 32px;
        border-radius: 16px;
        margin-bottom: 24px;
        box-shadow: 0 4px 20px rgba(30,64,175,.25);
    }
    .cw-header h1 { color: #ffffff !important; margin: 0 0 6px; font-size: 1.9rem; }
    .cw-header p  { color: #dbeafe !important; margin: 0; font-size: .95rem; }

    /* ── White card ── */
    .cw-card {
        background: #ffffff;
        border-radius: 14px;
        padding: 22px;
        margin-bottom: 18px;
        box-shadow: 0 2px 10px rgba(0,0,0,.07);
        border: 1px solid #e2e8f0;
    }
    .cw-card h4 {
        color: #1e40af !important;
        font-size: .95rem;
        font-weight: 700;
        margin: 0 0 12px;
        padding-bottom: 8px;
        border-bottom: 2px solid #e2e8f0;
    }
    .cw-card p {
        color: #334155 !important;
        font-size: .9rem;
        line-height: 1.7;
        margin: 4px 0;
    }

    /* ── Metric tile ── */
    .cw-metric {
        background: #ffffff;
        border-radius: 12px;
        padding: 20px 16px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,.07);
        border: 1px solid #e2e8f0;
        border-top: 4px solid #1e40af;
    }
    .cw-metric .val {
        font-size: 1.7rem;
        font-weight: 700;
        color: #1e40af !important;
    }
    .cw-metric .lbl {
        font-size: .82rem;
        color: #64748b !important;
        margin-top: 4px;
    }

    /* ── Result boxes ── */
    .cw-approved {
        background: #f0fdf4;
        border: 2px solid #16a34a;
        border-radius: 16px;
        padding: 28px;
        text-align: center;
        margin-top: 12px;
    }
    .cw-approved h2 { color: #15803d !important; font-size: 1.8rem; margin: 0 0 8px; }
    .cw-approved p  { color: #166534 !important; margin: 0; }

    .cw-rejected {
        background: #fff1f2;
        border: 2px solid #dc2626;
        border-radius: 16px;
        padding: 28px;
        text-align: center;
        margin-top: 12px;
    }
    .cw-rejected h2 { color: #b91c1c !important; font-size: 1.8rem; margin: 0 0 8px; }
    .cw-rejected p  { color: #991b1b !important; margin: 0; }

    /* ── Section label ── */
    .cw-label {
        font-size: 1rem;
        font-weight: 700;
        color: #1e40af !important;
        margin: 18px 0 10px;
        padding-left: 10px;
        border-left: 4px solid #1e40af;
    }

    footer    { visibility: hidden; }
    #MainMenu { visibility: hidden; }
    </style>
    """, unsafe_allow_html=True)


def render_sidebar(state: dict) -> str:
    with st.sidebar:
        st.markdown("## 💳 CreditWise")
        st.markdown("*Loan Approval Intelligence*")
        st.markdown("---")
        page = st.radio("Navigation", [
            "🏠 Overview",
            "🔮 Predict Loan",
            "📊 EDA & Insights",
            "🤖 Model Comparison",
        ])
        st.markdown("---")
        raw_df = state["raw_df"]
        best   = max(state["results"], key=lambda k: state["results"][k]["Precision"])
        pct    = (raw_df["Loan_Approved"] == "Yes").mean() * 100
        st.markdown("**📊 Dataset Stats**")
        st.markdown(f"- Total Records: **{len(raw_df):,}**")
        st.markdown(f"- Approval Rate: **{pct:.1f}%**")
        st.markdown(f"- Features: **{len(state['feature_cols'])}**")
        st.markdown("---")
        st.markdown("**🏆 Best Model**")
        st.markdown(f"- **{best}**")
        st.markdown(f"- Precision: **{state['results'][best]['Precision']:.3f}**")
    return page


def page_overview(state: dict):
    st.markdown("""<div class="cw-header">
        <h1>💳 CreditWise — Loan Approval System</h1>
        <p>ML-powered prediction using Logistic Regression, KNN & Naive Bayes</p>
    </div>""", unsafe_allow_html=True)

    raw_df = state["raw_df"]
    best   = max(state["results"], key=lambda k: state["results"][k]["Precision"])
    total  = len(raw_df)
    app    = (raw_df["Loan_Approved"] == "Yes").sum()
    rej    = total - app

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="cw-metric"><div class="val">{total:,}</div><div class="lbl">📁 Total Applicants</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="cw-metric" style="border-top-color:#16a34a"><div class="val" style="color:#16a34a!important">{app:,}</div><div class="lbl">✅ Approved</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="cw-metric" style="border-top-color:#dc2626"><div class="val" style="color:#dc2626!important">{rej:,}</div><div class="lbl">❌ Rejected</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="cw-metric" style="border-top-color:#7c3aed"><div class="val" style="color:#7c3aed!important">{state["results"][best]["Precision"]:.3f}</div><div class="lbl">🏆 Best Precision</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""<div class="cw-card"><h4>📌 Project Pipeline</h4>
            <p>1. 🧹 <b>Data Cleaning</b> — Mean/mode imputation</p>
            <p>2. 🔡 <b>Encoding</b> — Label + One-Hot encoding</p>
            <p>3. ⚙️ <b>Feature Engineering</b> — Squared DTI & Credit Score</p>
            <p>4. 📐 <b>Scaling</b> — StandardScaler normalization</p>
            <p>5. 🤖 <b>Models</b> — Logistic Regression, KNN, Naive Bayes</p>
            <p>6. 🏆 <b>Best</b> — Naive Bayes (highest precision)</p>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="cw-card"><h4>📋 Features Used</h4>', unsafe_allow_html=True)
        feat_df = pd.DataFrame({
            "Feature": ["Applicant Income","Coapplicant Income","Credit Score",
                        "DTI Ratio","Loan Amount","Loan Term","Savings",
                        "Collateral Value","Employment Status","Marital Status",
                        "Education Level","Gender","Loan Purpose",
                        "Property Area","Employer Category"],
            "Type": ["Numeric"]*8 + ["Categorical"]*7,
        })
        st.dataframe(feat_df, use_container_width=True, hide_index=True,
                     height=290, column_config={
                         "Feature": st.column_config.TextColumn("Feature", width="medium"),
                         "Type":    st.column_config.TextColumn("Type",    width="small"),
                     })
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="cw-label">🔢 Sample Data</div>', unsafe_allow_html=True)
    st.dataframe(raw_df.drop("Applicant_ID", axis=1).head(8),
                 use_container_width=True, hide_index=False)


def page_predict(state: dict):
    st.markdown("""<div class="cw-header">
        <h1>🔮 Predict Loan Approval</h1>
        <p>Fill in the applicant details to get an instant prediction</p>
    </div>""", unsafe_allow_html=True)

    model_choice = st.selectbox("🤖 Choose Prediction Model", [
        "Naive Bayes (Best — Highest Precision)",
        "Logistic Regression",
        "KNN (k=5)",
    ])
    state["selected_model"] = {
        "Naive Bayes (Best — Highest Precision)": "Naive Bayes",
        "Logistic Regression":                    "Logistic Regression",
        "KNN (k=5)":                              "KNN (k=5)",
    }[model_choice]

    with st.form("predict_form"):
        st.markdown('<div class="cw-label">👤 Personal Information</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            gender     = st.selectbox("Gender",           ["Male", "Female"])
            age        = st.number_input("Age",            18, 80, 35)
        with c2:
            marital    = st.selectbox("Marital Status",   ["Married", "Single"])
            dependents = st.number_input("Dependents",     0, 10, 0)
        with c3:
            education  = st.selectbox("Education Level",  ["Graduate", "Not Graduate"])
            employment = st.selectbox("Employment Status", ["Salaried", "Self-employed", "Contract", "Unemployed"])

        st.markdown('<div class="cw-label">💰 Financial Details</div>', unsafe_allow_html=True)
        c4, c5, c6 = st.columns(3)
        with c4:
            app_income   = st.number_input("Applicant Income (₹)",    0, 1_000_000, 50_000, step=1000)
            coapp_income = st.number_input("Co-applicant Income (₹)", 0,   500_000,      0, step=1000)
        with c5:
            credit_score = st.slider("Credit Score", 300, 900, 700)
            savings      = st.number_input("Savings (₹)", 0, 10_000_000, 100_000, step=5000)
        with c6:
            dti_ratio = st.slider("DTI Ratio  (0 = best)", 0.0, 1.0, 0.3, 0.01)
            existing  = st.number_input("Existing Loans", 0, 10, 0)

        st.markdown('<div class="cw-label">🏦 Loan Details</div>', unsafe_allow_html=True)
        c7, c8, c9 = st.columns(3)
        with c7:
            loan_amount = st.number_input("Loan Amount (₹)", 10_000, 10_000_000, 500_000, step=10_000)
            loan_term   = st.selectbox("Loan Term (months)", [12, 24, 36, 60, 84, 120, 180, 240, 360])
        with c8:
            loan_purpose = st.selectbox("Loan Purpose",      ["Home", "Car", "Education", "Business", "Personal"])
            collateral   = st.number_input("Collateral Value (₹)", 0, 20_000_000, 200_000, step=10_000)
        with c9:
            prop_area    = st.selectbox("Property Area",     ["Urban", "Semiurban", "Rural"])
            employer_cat = st.selectbox("Employer Category", ["Private", "Government", "MNC", "Business", "Unemployed"])

        submitted = st.form_submit_button("🚀 Predict Loan Approval", use_container_width=True, type="primary")

    if submitted:
        input_dict = {
            "Applicant_Income":   app_income,
            "Coapplicant_Income": coapp_income,
            "Age": age, "Dependents": dependents,
            "Existing_Loans": existing, "Savings": savings,
            "Collateral_Value": collateral, "Loan_Amount": loan_amount,
            "Loan_Term": loan_term,
            "Education_Level":   1 if education == "Graduate" else 0,
            "Employment_Status": employment, "Marital_Status": marital,
            "Loan_Purpose": loan_purpose, "Property_Area": prop_area,
            "Gender": gender, "Employer_Category": employer_cat,
        }
        prediction = model.predict(input_dict, dti_ratio, credit_score, state)

        if prediction == 1:
            st.markdown("""<div class="cw-approved">
                <h2>✅ Loan Approved!</h2>
                <p>Based on the provided details, this application is likely to be <b>approved</b>.</p>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""<div class="cw-rejected">
                <h2>❌ Loan Rejected</h2>
                <p>Based on the provided details, this application is likely to be <b>rejected</b>.</p>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="cw-label">📊 Key Factors</div>', unsafe_allow_html=True)
        fc1, fc2, fc3, fc4 = st.columns(4)
        cs_col = "#16a34a" if credit_score >= 700 else "#dc2626"
        dt_col = "#16a34a" if dti_ratio    <  0.4 else "#dc2626"
        with fc1:
            st.markdown(f'<div class="cw-metric" style="border-top-color:{cs_col}"><div class="val" style="color:{cs_col}!important">{credit_score}</div><div class="lbl">Credit Score</div></div>', unsafe_allow_html=True)
        with fc2:
            st.markdown(f'<div class="cw-metric" style="border-top-color:{dt_col}"><div class="val" style="color:{dt_col}!important">{dti_ratio:.2f}</div><div class="lbl">DTI Ratio</div></div>', unsafe_allow_html=True)
        with fc3:
            st.markdown(f'<div class="cw-metric"><div class="val">₹{app_income:,}</div><div class="lbl">Applicant Income</div></div>', unsafe_allow_html=True)
        with fc4:
            st.markdown(f'<div class="cw-metric"><div class="val">₹{loan_amount:,}</div><div class="lbl">Loan Amount</div></div>', unsafe_allow_html=True)


def page_eda(state: dict):
    st.markdown("""<div class="cw-header">
        <h1>📊 Exploratory Data Analysis</h1>
        <p>Visual insights from the loan approval dataset</p>
    </div>""", unsafe_allow_html=True)

    raw_df = state["raw_df"]
    proc   = state["processed_df"]

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="cw-label">Loan Approval Distribution</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(5, 4))
        counts = raw_df["Loan_Approved"].value_counts()
        wedges, texts, autos = ax.pie(
            counts, labels=["Approved", "Rejected"],
            autopct="%1.1f%%", colors=["#16a34a", "#dc2626"],
            startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 2})
        for t in texts: t.set_color("#0f172a"); t.set_fontsize(11)
        for t in autos: t.set_color("#ffffff"); t.set_fontweight("bold")
        st.pyplot(fig, use_container_width=True); plt.close()

    with c2:
        st.markdown('<div class="cw-label">Education vs Approval</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(5, 4))
        edu = raw_df.groupby(["Education_Level", "Loan_Approved"]).size().unstack(fill_value=0)
        edu.plot(kind="bar", ax=ax, color=["#dc2626", "#16a34a"], edgecolor="white", width=0.6)
        ax.set_xlabel("Education Level"); ax.set_ylabel("Count")
        ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
        ax.legend(["Rejected", "Approved"])
        plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="cw-label">Credit Score Distribution</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6, 4))
        for lbl, col, name in [("Yes", "#16a34a", "Approved"), ("No", "#dc2626", "Rejected")]:
            ax.hist(raw_df[raw_df["Loan_Approved"] == lbl]["Credit_Score"].dropna(),
                    bins=20, alpha=0.65, color=col, label=name, edgecolor="white")
        ax.set_xlabel("Credit Score"); ax.set_ylabel("Count")
        ax.legend(); plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    with c4:
        st.markdown('<div class="cw-label">Income by Approval</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6, 4))
        groups = [raw_df[raw_df["Loan_Approved"] == l]["Applicant_Income"].dropna()
                  for l in ["Yes", "No"]]
        ax.boxplot(groups, labels=["Approved", "Rejected"], patch_artist=True,
                   boxprops=dict(facecolor="#dbeafe", color="#1e40af"),
                   medianprops=dict(color="#1e40af", linewidth=2),
                   whiskerprops=dict(color="#64748b"),
                   capprops=dict(color="#64748b"))
        ax.set_ylabel("Income")
        plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    c5, c6 = st.columns(2)
    with c5:
        st.markdown('<div class="cw-label">Loan Purpose Breakdown</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6, 4))
        lp   = raw_df["Loan_Purpose"].value_counts()
        bars = ax.bar(lp.index, lp.values,
                      color=["#1e40af", "#7c3aed", "#0891b2", "#16a34a", "#d97706"],
                      edgecolor="white", width=0.6)
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1,
                    str(int(b.get_height())), ha="center", fontsize=9, fontweight="bold")
        ax.set_xlabel("Purpose"); ax.set_ylabel("Count")
        ax.tick_params(axis="x", rotation=10)
        plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    with c6:
        st.markdown('<div class="cw-label">Employment vs Approval</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6, 4))
        emp = raw_df.groupby(["Employment_Status", "Loan_Approved"]).size().unstack(fill_value=0)
        emp.plot(kind="barh", ax=ax, color=["#dc2626", "#16a34a"], edgecolor="white")
        ax.set_xlabel("Count"); ax.set_ylabel("")
        ax.legend(["Rejected", "Approved"])
        plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="cw-label">🔥 Correlation Heatmap</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(14, 6))
    corr = proc.select_dtypes(include="number").corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
                mask=mask, ax=ax, linewidths=0.5,
                annot_kws={"size": 7, "color": "#0f172a"}, linecolor="#e2e8f0")
    plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()


def page_models(state: dict):
    st.markdown("""<div class="cw-header">
        <h1>🤖 Model Comparison</h1>
        <p>Performance evaluation of all three classifiers</p>
    </div>""", unsafe_allow_html=True)

    results = state["results"]
    best    = max(results, key=lambda k: results[k]["Precision"])
    mdf     = pd.DataFrame({
        n: {"Accuracy": round(r["Accuracy"], 4), "Precision": round(r["Precision"], 4),
            "Recall":   round(r["Recall"],   4), "F1 Score":  round(r["F1"],        4)}
        for n, r in results.items()
    }).T

    st.markdown('<div class="cw-label">📋 Performance Metrics</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([2, 1])
    with col1:
        st.dataframe(
            mdf.style.highlight_max(axis=0, props="background-color:#1e40af; color:#ffffff; font-weight:bold;").format("{:.4f}"),
            use_container_width=True,
        )
    with col2:
        st.markdown(f"""<div class="cw-card"><h4>🏆 Best Model</h4>
            <p><b>Model:</b> {best}</p>
            <p><b>Precision:</b> {mdf.loc[best,'Precision']:.4f}</p>
            <p><b>Accuracy:</b>  {mdf.loc[best,'Accuracy']:.4f}</p>
            <p><b>F1 Score:</b>  {mdf.loc[best,'F1 Score']:.4f}</p>
            <p style="margin-top:10px; padding:10px; background:#eff6ff; border-radius:8px;
               border-left:3px solid #1e40af; color:#1e40af!important">
            Naive Bayes has the highest <b>Precision</b> — fewest false approvals.
            </p>
        </div>""", unsafe_allow_html=True)

    st.markdown('<div class="cw-label">📊 Visual Comparison</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    mlabels = ["Accuracy", "Precision", "Recall", "F1 Score"]
    x, w    = np.arange(len(mlabels)), 0.25
    for i, (name, row) in enumerate(mdf.iterrows()):
        bars = ax.bar(x + i * w, [row[m] for m in mlabels], w,
                      label=name, color=["#1e40af", "#7c3aed", "#16a34a"][i],
                      edgecolor="white", alpha=0.9)
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.005,
                    f"{b.get_height():.3f}", ha="center", va="bottom",
                    fontsize=8, fontweight="bold")
    ax.set_xticks(x + w); ax.set_xticklabels(mlabels, fontsize=11)
    ax.set_ylim(0, 1.15); ax.set_ylabel("Score")
    ax.legend(loc="lower right")
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="cw-label">🔲 Confusion Matrices</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, (name, res) in enumerate(results.items()):
        with cols[i]:
            st.markdown(f"**{name}**")
            fig, ax = plt.subplots(figsize=(4, 3.5))
            sns.heatmap(res["CM"], annot=True, fmt="d", cmap="Blues",
                        xticklabels=["Rejected", "Approved"],
                        yticklabels=["Rejected", "Approved"],
                        ax=ax, linewidths=0.5,
                        annot_kws={"color": "#0f172a", "fontsize": 13, "fontweight": "bold"})
            ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
            plt.tight_layout(); st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown('<div class="cw-label">⚙️ Model Descriptions</div>', unsafe_allow_html=True)
    d1, d2, d3 = st.columns(3)
    with d1:
        st.markdown("""<div class="cw-card"><h4>📈 Logistic Regression</h4>
            <p>Linear classifier using sigmoid function. Simple, interpretable,
            works well with scaled features.</p></div>""", unsafe_allow_html=True)
    with d2:
        st.markdown("""<div class="cw-card"><h4>📍 K-Nearest Neighbors</h4>
            <p>Distance-based classifier voting from 5 nearest training examples.
            Sensitive to feature scaling.</p></div>""", unsafe_allow_html=True)
    with d3:
        st.markdown("""<div class="cw-card"><h4>🏆 Naive Bayes (Best)</h4>
            <p>Probabilistic Bayes' theorem classifier. Fast, robust, and achieves
            the highest precision on this dataset.</p></div>""", unsafe_allow_html=True)