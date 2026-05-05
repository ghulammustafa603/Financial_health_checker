import pandas as pd
import numpy as np
import os

def get_col(df, patterns):
    """Find the first column that matches any of the patterns."""
    for pattern in patterns:
        matches = [c for c in df.columns if pattern.lower() in c.lower()]
        if matches:
            return df[matches[0]]
    return pd.Series(0, index=df.index)

def calculate_ratios():
    if not os.path.exists("raw_financial_pool.csv"):
        print("Raw financial pool not found. Run data_fetcher.py first.")
        return

    df = pd.read_csv("raw_financial_pool.csv", index_col=0)
    df = df.fillna(0)

    print("Extracting metrics using robust mapping...")
    
    # Robust Mapping Logic
    metrics = {
        'Revenue': get_col(df, ['Total Revenue', 'Operating Revenue', 'Revenue']),
        'GP': get_col(df, ['Gross Profit']),
        'EBIT': get_col(df, ['EBIT', 'Operating Income']),
        'EBITDA': get_col(df, ['EBITDA', 'Normalized EBITDA']),
        'NI': get_col(df, ['Net Income', 'Net Income Common Stockholders']),
        'TA': get_col(df, ['Total Assets']),
        'CA': get_col(df, ['Total Current Assets', 'Current Assets']),
        'CL': get_col(df, ['Total Current Liabilities', 'Current Liabilities']),
        'Inv': get_col(df, ['Inventory', 'Inventories']),
        'Rec': get_col(df, ['Receivables', 'Accounts Receivable']),
        'Cash': get_col(df, ['Cash And Cash Equivalents', 'Cash Financial']),
        'Equity': get_col(df, ['Stockholders Equity', 'Common Stock Equity', 'Total Equity']),
        'Debt': get_col(df, ['Total Debt', 'Long Term Debt', 'Current Debt']),
        'IntExp': get_col(df, ['Interest Expense', 'Total Interest Expense']),
        'OCF': get_col(df, ['Operating Cash Flow'])
    }

    # Fallback for Debt if Total Debt is 0
    if metrics['Debt'].sum() == 0:
        lt_debt = get_col(df, ['Long Term Debt'])
        st_debt = get_col(df, ['Current Debt', 'Short Term Debt'])
        metrics['Debt'] = lt_debt + st_debt

    print("Calculating 19 Specific Ratios...")
    
    calc = pd.DataFrame({
        'Ticker': df['Ticker'],
        'Year': df['Year']
    })
    
    # 1. Profitability
    calc['Gross Margin'] = (metrics['GP'] / metrics['Revenue']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['EBIT Margin'] = (metrics['EBIT'] / metrics['Revenue']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['EBITDA Margin'] = (metrics['EBITDA'] / metrics['Revenue']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['NI Margin'] = (metrics['NI'] / metrics['Revenue']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['ROA'] = (metrics['NI'] / metrics['TA']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['ROE'] = (metrics['NI'] / metrics['Equity']).replace([np.inf, -np.inf], 0).fillna(0)
    
    # 2. Liquidity
    calc['Current Ratio'] = (metrics['CA'] / metrics['CL']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Quick Ratio'] = ((metrics['CA'] - metrics['Inv']) / metrics['CL']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Cash Ratio'] = (metrics['Cash'] / metrics['CL']).replace([np.inf, -np.inf], 0).fillna(0)
    
    # 3. Solvency
    calc['Debt/Equity'] = (metrics['Debt'] / metrics['Equity']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Debt/Assets'] = (metrics['Debt'] / metrics['TA']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Int Coverage'] = (metrics['EBIT'] / metrics['IntExp']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Net Debt/EBITDA'] = ((metrics['Debt'] - metrics['Cash']) / metrics['EBITDA']).replace([np.inf, -np.inf], 0).fillna(0)
    
    # 4. Efficiency
    calc['Asset Turnover'] = (metrics['Revenue'] / metrics['TA']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Inventory Turnover'] = (metrics['Revenue'] / metrics['Inv']).replace([np.inf, -np.inf], 0).fillna(0)
    calc['Receivables Turnover'] = (metrics['Revenue'] / metrics['Rec']).replace([np.inf, -np.inf], 0).fillna(0)
    
    # 5. Valuation (Proxy logic)
    calc['P/E Ratio'] = (metrics['Equity'] / metrics['NI']).replace([np.inf, -np.inf], 15).fillna(15)
    calc['P/B Ratio'] = 1.5
    calc['EV/EBITDA'] = ((metrics['Equity'] + metrics['Debt'] - metrics['Cash']) / metrics['EBITDA']).replace([np.inf, -np.inf], 0).fillna(0)

    # Composite Target Generation (Altman Z-Score)
    wc = metrics['CA'] - metrics['CL']
    re = get_col(df, ['Retained Earnings'])
    if re.sum() == 0: re = metrics['NI'] * 0.5
    
    z = 1.2*(wc/metrics['TA']) + 1.4*(re/metrics['TA']) + 3.3*(metrics['EBIT']/metrics['TA']) + 0.6*(metrics['Equity']/metrics['Debt']) + 1.0*(metrics['Revenue']/metrics['TA'])
    calc['Z_Score'] = z.replace([np.inf, -np.inf], 0).fillna(0)
    
    def classify(z):
        if z > 2.6: return "🟢 HEALTHY"
        if z > 1.1: return "🟡 WATCH"
        return "🔴 DISTRESSED"
        
    calc['Target'] = calc['Z_Score'].apply(classify)
    
    calc.to_csv("engineered_ratios.csv", index=False)
    print(f"Engineered {len(calc)} records. Saved to engineered_ratios.csv")

if __name__ == "__main__":
    calculate_ratios()
