# 💳 CreditWise — Loan Approval Prediction System

A Machine Learning web application built with **Streamlit** that predicts whether a loan application will be approved or rejected based on applicant financial and personal details.

---

## 📌 Project Overview

CreditWise is a minor ML project that uses three classification algorithms to predict loan approval. The app provides an interactive UI for predictions, exploratory data analysis, and model performance comparison.

---

## 🚀 Features

- 🔮 **Loan Prediction** — Fill in applicant details and get instant approval/rejection result
- 📊 **EDA & Insights** — Visual charts showing data patterns and distributions
- 🤖 **Model Comparison** — Compare Accuracy, Precision, Recall and F1 Score of all three models
- 📋 **Dataset Overview** — Sample data and feature descriptions

---

## 🧠 Machine Learning Pipeline

| Step | Description |
|------|-------------|
| 1. Data Cleaning | Mean/mode imputation for missing values |
| 2. Encoding | Label Encoding + One-Hot Encoding for categorical columns |
| 3. Feature Engineering | Squared DTI Ratio and Credit Score features |
| 4. Scaling | StandardScaler normalization |
| 5. Model Training | Logistic Regression, KNN (k=5), Naive Bayes |
| 6. Evaluation | Accuracy, Precision, Recall, F1 Score |

---

## 🏆 Model Results

| Model | Accuracy | Precision | Recall | F1 Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 0.8750 | 0.7903 | 0.8033 | 0.7967 |
| KNN (k=5) | 0.7550 | 0.6200 | 0.5082 | 0.5586 |
| **Naive Bayes** | **0.8650** | **0.7833** | **0.7705** | **0.7769** |

> ✅ **Best Model: Logistic Regression** — Highest overall Precision on test data

---

## 📁 Project Structure

```
Lonify-CreditWiseLoan/
├── app.py                   # Main entry point
├── model.py                 # ML pipeline — data loading, training, prediction
├── ui.py                    # UI — all pages and styling
├── loan_approval_data.csv   # Dataset
├── README.md                # Project documentation
└── venv/                    # Virtual environment (not uploaded to GitHub)
```

---

## 📊 Dataset

- **Total Records:** 1,000
- **Approval Rate:** ~70%
- **Features:** 15 (8 Numeric, 7 Categorical)

### Features Used

| Feature | Type |
|---------|------|
| Applicant Income | Numeric |
| Co-applicant Income | Numeric |
| Credit Score | Numeric |
| DTI Ratio | Numeric |
| Loan Amount | Numeric |
| Loan Term | Numeric |
| Savings | Numeric |
| Collateral Value | Numeric |
| Employment Status | Categorical |
| Marital Status | Categorical |
| Education Level | Categorical |
| Gender | Categorical |
| Loan Purpose | Categorical |
| Property Area | Categorical |
| Employer Category | Categorical |

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/YourUsername/Lonify-CreditWiseLoan.git
cd Lonify-CreditWiseLoan
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install streamlit scikit-learn pandas numpy matplotlib seaborn
```

### 4. Run the app
```bash
python -m streamlit run app.py
```

### 5. Open in browser
```
http://localhost:8501
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Programming Language |
| Streamlit | Web UI Framework |
| Scikit-learn | Machine Learning Models |
| Pandas | Data Manipulation |
| NumPy | Numerical Computing |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Charts |

---

## 📷 Screenshots

### 🏠 Overview Page
Shows dataset statistics, project pipeline and sample data.

### 🔮 Predict Loan Page
Input form for applicant details with instant prediction result.

### 📊 EDA & Insights Page
Charts showing approval distribution, credit score analysis, income patterns and more.

### 🤖 Model Comparison Page
Performance metrics table, bar chart comparison and confusion matrices.

---

## 👨‍💻 Author

Made with ❤️ as a Minor ML Project
