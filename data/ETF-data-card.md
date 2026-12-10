# ETF historical-price data card

**File:** `etf_monthly_prices.csv`  
**Observation dates:** October 2021–September 2026 (60 month-end prices; 59 monthly returns)  
**Reported source and download date:** Yahoo Finance; October 22, 2026, as stated in Lab 15.  
**Local origin:** Copied from `classrepo/TICKER-research/prices.csv`; no market data was downloaded or added while creating this project.

The figures are retained as supplied by the existing Lab 15 exercise. The raw retrieval request, field-level adjustment methodology, and independent source verification were not included with that file. Treat this as course-provided historical input, not validated point-in-time market data. Historical annualized arithmetic returns, volatilities, and correlations are descriptive estimates, not forecasts or expected returns.

The corrected portfolio calculation rebalances annually at the first available month-end observation of each calendar year. Asset weights drift between those dates. The old fixed-weight monthly-rebalanced calculation is retained only for comparison. The corrected gross results exclude transaction costs, while net-cost sensitivities are explicitly labeled.

The Lab 15 report states 60 monthly adjusted closing prices from October 2021 through September 2026 and a download date of October 22, 2026. Project calculations use the CSV as supplied. Verify source and adjustment settings before using these observations in a graded final analysis.
