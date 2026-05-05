import pandas as pd
import os

excel_path = r"C:\Users\gm529\OneDrive\Desktop\KSE100_Financial_Health_5Year_Dataset.xlsx"
output_dir = r"e:\AI theory\financialheathchecker"

if os.path.exists(excel_path):
    print(f"Found Excel file at {excel_path}")
    try:
        # Load Raw Financial Data
        raw_data = pd.read_excel(excel_path, sheet_name="Raw Financial Data", header=3)
        raw_data.to_csv(os.path.join(output_dir, "KSE100_Financial_Health_5Year_Dataset.xlsx - Raw Financial Data.csv"), index=False)
        print("Exported Raw Financial Data to CSV.")
        
        # Load Health Score Engine
        health_data = pd.read_excel(excel_path, sheet_name="Health Score Engine", header=3)
        health_data.to_csv(os.path.join(output_dir, "KSE100_Financial_Health_5Year_Dataset.xlsx - Health Score Engine.csv"), index=False)
        print("Exported Health Score Engine to CSV.")
        
    except Exception as e:
        print(f"Error during export: {e}")
else:
    print(f"Excel file not found at {excel_path}")
