import yfinance as yf
import pandas as pd
import time
import os

# Select KSE 100 Tickers
TICKERS = [
    "OGDC.KA", "PPL.KA", "MARI.KA", "POL.KA", "LUCK.KA", 
    "HBL.KA", "MCB.KA", "UBL.KA", "NBP.KA", "MEBL.KA",
    "FFC.KA", "EFERT.KA", "ENGRO.KA", "FATIMA.KA", "PSO.KA",
    "SHEL.KA", "APL.KA", "HUBC.KA", "KEL.KA", "KAPCO.KA",
    "SYS.KA", "TRG.KA", "AVN.KA", "LCI.KA", "LOTCHEM.KA"
]

def fetch_data():
    all_years_data = []
    
    for ticker_symbol in TICKERS:
        print(f"Fetching {ticker_symbol}...")
        try:
            tk = yf.Ticker(ticker_symbol)
            
            # Fetch financials
            income = tk.financials
            balance = tk.balance_sheet
            cashflow = tk.cashflow
            
            if income.empty or balance.empty:
                print(f"Skipping {ticker_symbol}: Incomplete data")
                continue
                
            # Align and combine
            df = pd.concat([income, balance, cashflow]).T
            df = df.loc[:,~df.columns.duplicated()]
            
            # Basic metadata
            df['Ticker'] = ticker_symbol.replace(".KA", "")
            df['Year'] = df.index.year
            
            # Filter for 2020-2025
            df = df[(df['Year'] >= 2020) & (df['Year'] <= 2025)]
            
            all_years_data.append(df)
            time.sleep(1) # Respect rate limits
            
        except Exception as e:
            print(f"Error fetching {ticker_symbol}: {e}")
            
    if not all_years_data:
        print("No data fetched. Check connection.")
        return
        
    final_df = pd.concat(all_years_data)
    final_df.to_csv("raw_financial_pool.csv")
    print(f"Fetched {len(final_df)} records. Saved to raw_financial_pool.csv")

if __name__ == "__main__":
    fetch_data()
