import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer
import joblib
import os

def train_ratio_model():
    data_path = "engineered_ratios.csv"
    if not os.path.exists(data_path):
        print("Engineered ratios not found. Run ratio_engine.py first.")
        return

    df = pd.read_csv(data_path)
    
    # CRITICAL: Select ONLY the 19 ratios as features
    X_cols = [
        'Gross Margin', 'EBIT Margin', 'EBITDA Margin', 'NI Margin', 'ROA', 'ROE',
        'Current Ratio', 'Quick Ratio', 'Cash Ratio',
        'Debt/Equity', 'Debt/Assets', 'Int Coverage', 'Net Debt/EBITDA',
        'Asset Turnover', 'Inventory Turnover', 'Receivables Turnover',
        'P/E Ratio', 'P/B Ratio', 'EV/EBITDA'
    ]
    
    X = df[X_cols]
    y = df["Target"]
    
    # Handle missing data using Median Imputation
    imputer = SimpleImputer(strategy='median')
    X_imputed = imputer.fit_transform(X)
    
    # Encode target
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X_imputed, y_encoded, test_size=0.2, random_state=42)
    
    print(f"Training Ratio-Exclusive Model on {len(X_cols)} features...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    score = clf.score(X_test, y_test)
    print(f"Model Accuracy (Ratio-Only): {score:.2f}")
    
    # Save artifacts
    joblib.dump(clf, "ratio_model.pkl")
    joblib.dump(le, "ratio_label_encoder.pkl")
    joblib.dump(imputer, "ratio_imputer.pkl")
    joblib.dump(X_cols, "ratio_feature_list.pkl")
    
    print("Training complete. Ratio-based artifacts saved.")

if __name__ == "__main__":
    train_ratio_model()
