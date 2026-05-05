import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

def train_model():
    # Load data
    if not pd.io.common.file_exists("financial_data.csv"):
        print("Data file not found. Please run data_generator.py first.")
        return

    df = pd.read_csv("financial_data.csv")
    
    # Features and Target
    X = df.drop(["Ticker", "Health_Status"], axis=1)
    y = df["Health_Status"]
    
    # Encode target
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
    
    # Train model
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    # Evaluation (Simple)
    score = clf.score(X_test, y_test)
    print(f"Model Accuracy: {score:.2f}")
    
    # Save model and encoder
    joblib.dump(clf, "financial_model.pkl")
    joblib.dump(le, "label_encoder.pkl")
    
    # Save feature importances
    importances = dict(zip(X.columns, clf.feature_importances_))
    joblib.dump(importances, "feature_importances.pkl")
    
    print("Model, Label Encoder, and Feature Importances saved.")

if __name__ == "__main__":
    train_model()
