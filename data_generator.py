import pandas as pd
import numpy as np
import os

# Set seed for reproducibility
np.random.seed(42)

def generate_mock_data(n_companies=100):
    tickers = [
        "OGDC", "ENGRO", "LUCK", "HUBC", "MCB", "UBL", "HBL", "EFERT", "POL", "PPL",
        "PSO", "SHEL", "ATRL", "NRL", "MARI", "BAFL", "BAHL", "MEBL", "AKBL", "FABL",
        "LCI", "LOTCHEM", "FFC", "FFBL", "DAWH", "FATIMA", "GATM", "NML", "KTML", "ILP",
        "MLCF", "CHCC", "PIOC", "DGKC", "ACPL", "POWER", "THALL", "INDU", "PSMC", "GHNI",
        "PAEL", "TRG", "SYS", "AVN", "NETSOL", "OCTOPUS", "AGP", "FEROZ", "ABOT", "GLAXO",
        "SEARL", "HINO", "MTL", "AGL", "ANL", "ASL", "ASTL", "ATLH", "BATA", "BCL",
        "BIPL", "BOCP", "CEPB", "COLG", "CPHL", "CSAP", "DCR", "DFML", "EPCL", "EXIDE",
        "FCEPL", "FLYNG", "GADT", "GGGL", "GHGL", "GTYR", "HASCOL", "HUMNL", "IBLHL", "IDYM",
        "ISL", "JDWS", "KAPCO", "KEL", "KOHC", "KOSM", "LOADS", "LPGL", "MUGHAL", "NATF",
        "NPL", "NRL", "PAKOXY", "PIBTL", "PICT", "PPP", "PRET", "PTC", "RMPL", "SNGP",
        "SSGC", "TPL", "TPLP", "UNITY", "YOUW"
    ]
    
    # Ensure we have exactly n_companies
    if len(tickers) < n_companies:
        tickers = tickers * (n_companies // len(tickers) + 1)
    tickers = tickers[:n_companies]

    data = []
    for ticker in tickers:
        # Randomly decide a health "profile"
        profile = np.random.choice(["Healthy", "Warning", "Distressed"], p=[0.4, 0.4, 0.2])
        
        if profile == "Healthy":
            debt_to_equity = np.random.uniform(0.1, 0.8)
            current_ratio = np.random.uniform(1.5, 3.5)
            roe = np.random.uniform(15, 40)
            eps = np.random.uniform(10, 100)
            operating_margin = np.random.uniform(15, 50)
            status = "Healthy"
        elif profile == "Warning":
            debt_to_equity = np.random.uniform(0.8, 1.8)
            current_ratio = np.random.uniform(1.0, 1.5)
            roe = np.random.uniform(5, 15)
            eps = np.random.uniform(1, 10)
            operating_margin = np.random.uniform(5, 15)
            status = "Warning"
        else: # Distressed
            debt_to_equity = np.random.uniform(1.8, 5.0)
            current_ratio = np.random.uniform(0.1, 1.0)
            roe = np.random.uniform(-20, 5)
            eps = np.random.uniform(-50, 1)
            operating_margin = np.random.uniform(-10, 5)
            status = "Distressed"
            
        data.append({
            "Ticker": ticker,
            "Debt-to-Equity Ratio": debt_to_equity,
            "Current Ratio": current_ratio,
            "ROE (%)": roe,
            "EPS": eps,
            "Operating Margin (%)": operating_margin,
            "Health_Status": status
        })
    
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    df = generate_mock_data(100)
    df.to_csv("financial_data.csv", index=False)
    print("Mock data generated and saved to financial_data.csv")
