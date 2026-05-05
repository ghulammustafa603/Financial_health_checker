# KSE 100 Financial Health AI (FY2020 - FY2024)

This platform provides a comprehensive 5-year financial health analysis of companies listed on the KSE 100 index. It uses a machine learning model (Random Forest) trained on over 40 parameters to predict classification and visualize trajectories.

## Financial Parameter Categories

The AI evaluates companies across 10 distinct categories, each weighted to determine the final health score:

### 1. Income Statement Performance
Measures core earning power through Revenue growth, EBITDA, and Net Income consistency.

### 2. Balance Sheet Strength
Assesses the foundation of the company, focusing on Asset quality and Equity levels.

### 3. Cash Flow Vitality
The "truth" behind the profits. Focuses on the ability to generate Free Cash Flow (FCF) after capital expenditures.

### 4. Profitability Ratios
Evaluates how efficiently a company converts revenue into profits (ROE, Net Margin).

### 5. Liquidity Ratios
Measures short-term survival capability. A Current Ratio < 1.0 is a significant red flag.

### 6. Leverage & Solvency
Checks long-term debt sustainability. High Debt/Equity ratios increase risk during interest rate hikes.

### 7. Efficiency Ratios
How well management uses assets and inventory to drive sales.

### 8. Market & Valuation
Integrates investor sentiment through P/E and P/B ratios.

### 9. Bank-Specific Metrics
Tailored analysis for financial institutions using NIM, NPL (Non-Performing Loans), and Capital Adequacy Ratios (CAR).

### 10. Health Engine Scores (Proprietary)
Synthesized scores for each of the above categories, plus the **Altman Z-Score** for bankruptcy prediction.

## Quick Start

1. **Extract CSVs**: `python excel_to_csv.py`
2. **Process Data**: `python data_processor.py`
3. **Train AI**: `python model_trainer.py`
4. **Run Dashboard**: `python -m streamlit run app.py`

---
**Lead Architect & Developer: Antigravity**
