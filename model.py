import pandas as pd
import numpy as np
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix,
)
import warnings
warnings.filterwarnings("ignore")
 
 
@st.cache_data
def load_and_train():
    df = pd.read_csv("loan_approval_data.csv")
 
    # ── Imputation ──────────────────────────────────────────────────────────
    cat_cols = df.select_dtypes(include=["object", "str"]).columns
    num_cols = df.select_dtypes(include=["number"]).columns
 
    df[num_cols] = SimpleImputer(strategy="mean").fit_transform(df[num_cols])
    df[cat_cols] = SimpleImputer(strategy="most_frequent").fit_transform(df[cat_cols])
 
    raw_df = df.copy()          # keep a clean copy for EDA before encoding
 
    df = df.drop("Applicant_ID", axis=1)
 
    # ── Label Encoding ───────────────────────────────────────────────────────
    le = LabelEncoder()
    df["Education_Level"] = le.fit_transform(df["Education_Level"])
    df["Loan_Approved"]   = le.fit_transform(df["Loan_Approved"])
 
    # ── One-Hot Encoding ─────────────────────────────────────────────────────
    ohe_cols = [
        "Employment_Status", "Marital_Status", "Loan_Purpose",
        "Property_Area", "Gender", "Employer_Category",
    ]
    ohe = OneHotEncoder(drop="first", sparse_output=False, handle_unknown="ignore")
    encoded    = ohe.fit_transform(df[ohe_cols])
    encoded_df = pd.DataFrame(
        encoded, columns=ohe.get_feature_names_out(ohe_cols), index=df.index
    )
    df = pd.concat([df.drop(columns=ohe_cols), encoded_df], axis=1)
 
    # ── Feature Engineering ──────────────────────────────────────────────────
    df["DTI_Ratio_sq"]    = df["DTI_Ratio"]    ** 2
    df["Credit_Score_sq"] = df["Credit_Score"] ** 2
 
    X = df.drop(columns=["Loan_Approved", "Credit_Score", "DTI_Ratio"])
    y = df["Loan_Approved"]
 
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
 
    scaler      = StandardScaler()
    X_train_s   = scaler.fit_transform(X_train)
    X_test_s    = scaler.transform(X_test)
 
    # ── Train Models ─────────────────────────────────────────────────────────
    model_defs = {
        "Logistic Regression": LogisticRegression(),
        "KNN (k=5)":           KNeighborsClassifier(n_neighbors=5),
        "Naive Bayes":         GaussianNB(),
    }
 
    results, trained = {}, {}
    for name, m in model_defs.items():
        m.fit(X_train_s, y_train)
        yp = m.predict(X_test_s)
        results[name] = {
            "Accuracy":  accuracy_score(y_test, yp),
            "Precision": precision_score(y_test, yp),
            "Recall":    recall_score(y_test, yp),
            "F1":        f1_score(y_test, yp),
            "CM":        confusion_matrix(y_test, yp),
        }
        trained[name] = m
 
    return {
        "trained":      trained,
        "scaler":       scaler,
        "ohe":          ohe,
        "feature_cols": X.columns.tolist(),
        "results":      results,
        "raw_df":       raw_df,
        "processed_df": df,
    }
 
 
def predict(input_dict, dti_ratio, credit_score, state):
    """Run prediction for a single applicant."""
    ohe     = state["ohe"]
    scaler  = state["scaler"]
    model   = state["trained"][state["selected_model"]]
    feature_cols = state["feature_cols"]
 
    ohe_input = pd.DataFrame([[
        input_dict["Employment_Status"],
        input_dict["Marital_Status"],
        input_dict["Loan_Purpose"],
        input_dict["Property_Area"],
        input_dict["Gender"],
        input_dict["Employer_Category"],
    ]], columns=[
        "Employment_Status", "Marital_Status", "Loan_Purpose",
        "Property_Area", "Gender", "Employer_Category",
    ])
    ohe_encoded = ohe.transform(ohe_input)
    ohe_df = pd.DataFrame(
        ohe_encoded,
        columns=ohe.get_feature_names_out([
            "Employment_Status", "Marital_Status", "Loan_Purpose",
            "Property_Area", "Gender", "Employer_Category",
        ]),
    )
 
    base = pd.DataFrame([{
        k: v for k, v in input_dict.items()
        if k not in ["Employment_Status","Marital_Status","Loan_Purpose",
                     "Property_Area","Gender","Employer_Category"]
    }])
    base["DTI_Ratio_sq"]    = dti_ratio    ** 2
    base["Credit_Score_sq"] = credit_score ** 2
 
    full = pd.concat([base.reset_index(drop=True), ohe_df.reset_index(drop=True)], axis=1)
    for col in feature_cols:
        if col not in full.columns:
            full[col] = 0
    full = full[feature_cols]
 
    scaled     = scaler.transform(full)
    prediction = model.predict(scaled)[0]
    return int(prediction)