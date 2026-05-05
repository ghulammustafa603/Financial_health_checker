import pandas as pd
import numpy as np
import os

def process_data():
    raw_path = "KSE100_Financial_Health_5Year_Dataset.xlsx - Raw Financial Data.csv"
    health_path = "KSE100_Financial_Health_5Year_Dataset.xlsx - Health Score Engine.csv"
    
    if not os.path.exists(raw_path) or not os.path.exists(health_path):
        print("Required CSV files not found. Please ensure they are in the project directory.")
        return None
    
    print("Loading data...")
    df_raw = pd.read_csv(raw_path)
    df_health = pd.read_csv(health_path)
    
    # Clean column names (remove newlines)
    df_raw.columns = [col.replace('\n', ' ').strip() for col in df_raw.columns]
    df_health.columns = [col.replace('\n', ' ').strip() for col in df_health.columns]
    
    print("Merging datasets...")
    df_merged = pd.merge(
        df_raw, 
        df_health, # Merge full health df to get all scores
        left_on=["Ticker", "Fiscal Year"], 
        right_on=["Ticker", "FY Year"], 
        how="inner"
    )
    
    # Drop redundant column
    if "FY Year" in df_merged.columns:
        df_merged = df_merged.drop("FY Year", axis=1)
    
    # Sort by Ticker and Year
    df_merged = df_merged.sort_values(["Ticker", "Fiscal Year"])
    
    # Replace "N/A" with NaN
    df_merged = df_merged.replace("N/A", np.nan)
    
    # Numeric conversion
    exclude_cols = ["Ticker", "CLASSIFICATION", "Fiscal Year", "Industry", "Sector"] # Added common non-numeric
    cols_to_convert = [c for c in df_merged.columns if c not in exclude_cols]
    
    for col in cols_to_convert:
        df_merged[col] = pd.to_numeric(df_merged[col], errors='coerce')
    
    print("Handling missing values (Median Imputation)...")
    # Using median imputation as requested
    for col in cols_to_convert:
        if df_merged[col].isnull().any():
            # Calculate median only for non-null values
            median_val = df_merged[col].median()
            if pd.isna(median_val):
                median_val = 0.0 # Fallback if whole column is null
            df_merged[col] = df_merged[col].fillna(median_val)
            
    output_path = "processed_financial_data.csv"
    df_merged.to_csv(output_path, index=False)
    print(f"Processed data saved to {output_path} ({len(df_merged)} records)")
    return df_merged

if __name__ == "__main__":
    process_data()
