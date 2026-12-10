# Final Financial Repair and Validation

## 1. Scope and first-person summary

I completed the Project 2 financial-method feedback audit and repaired the portfolio-side annual rebalancing and evidence-dependent mandate behavior. I did not change the corporate valuation, FCFF/FCFE stress results, frozen prediction, or investment recommendation. The historical and sensitivity figures below come from the existing ETF price file and the adapted portfolio code.

## 2. Original issue and financial significance

The original `historical_portfolio_metrics()` applied fixed weights to every monthly return. That is a monthly-rebalanced result, not a result consistent with Meridian Foundation's annual rebalancing mandate. The previous implementation also did not report the corrected net-of-cost treatment separately and did not include a starting wealth point in the drawdown calculation.

This matters because rebalancing changes drift and turnover, and it can alter historical return, volatility, drawdown, and cost estimates. Annual rebalancing is therefore a materially different historical methodology.

## 3. Code correction

I updated [portfolio.py](/Users/misrishah/FIN43900-Capstone/portfolio.py) so that:

- target weights are initialized at the start of the sample;
- weights drift between annual dates;
- annual rebalancing occurs at the first available month-end observation of each calendar year, before that month's return;
- maximum drawdown includes starting wealth of 1.00;
- monthly-rebalanced results remain available as an explicit comparison;
- gross results exclude costs; net results apply only the supplied illustrative cost basis points;
- one-way turnover equals half of absolute target-minus-drift weight changes.

The CPI + 4% and calendar-year loss checks now accept evidence and return PASS, FAIL, or UNKNOWN. They remain UNKNOWN when required evidence is missing. The committee gate uses those statuses rather than inventing financial evidence.

## 4. Old versus corrected historical results

### Full monthly sample

| Portfolio | Previous monthly-rebalanced return | Corrected annual-rebalanced return | Previous volatility | Corrected volatility | Previous drawdown | Corrected drawdown |
|---|---:|---:|---:|---:|---:|---:|
| Candidate | 6.637459% | 6.690106% | 11.170487% | 11.111523% | -21.233015% | -21.062096% |
| Benchmark | 6.259082% | 6.333542% | 12.333546% | 12.348508% | -23.763318% | -23.800905% |

### Most recent 36 monthly observations

| Portfolio | Previous monthly-rebalanced return | Corrected annual-rebalanced return | Previous volatility | Corrected volatility | Previous drawdown | Corrected drawdown |
|---|---:|---:|---:|---:|---:|---:|
| Candidate | 13.860409% | 13.983776% | 8.633019% | 8.653783% | -4.349600% | -4.387195% |
| Benchmark | 14.085422% | 14.238786% | 9.453938% | 9.460817% | -4.560926% | -4.590511% |

These historical figures are course-provided sample estimates, not forecasts or evidence that the CPI + 4% objective is satisfied.

## 5. Known-answer and synthetic tests

I added [test_final_financial_repairs.py](/Users/misrishah/FIN43900-Capstone/tests/test_final_financial_repairs.py). Independent synthetic examples verify:

- first-month drawdown starts from wealth 1.00;
- annual rebalancing occurs at the first observation of each calendar year;
- constant asset returns produce the same annual and monthly rebalanced return in the test fixture;
- CPI + 4% synthetic evidence can PASS or FAIL;
- missing cost or fewer than five aligned CPI observations remains UNKNOWN;
- calendar-year loss synthetic evidence can PASS or FAIL;
- missing calendar-year threshold or data remains UNKNOWN;
- complete synthetic mandate evidence changes committee gate behavior appropriately.

## 6. Executed portfolio sensitivities

### Estimation window

The corrected candidate result changed from 6.690106% return and 11.111523% volatility on the full sample to 13.983776% and 8.653783% on the recent 36-month window. The corrected benchmark changed from 6.333542% and 12.348508% to 14.238786% and 9.460817%. This shows that the selected estimation window materially changes historical estimates.

### VT expected-return assumption

Reducing the VT assumed annual return by one percentage point reduces the candidate classroom expected return from 6.58% to 5.98%. Volatility remains 9.993273% because volatility and covariance inputs were unchanged.

### Transaction-cost sensitivity

The corrected full-sample candidate method produced mean annual turnover of 2.384941%. At 25 basis points per dollar traded, net ending wealth was 1.347173 and net annualized arithmetic return was 6.683918%. At 50 basis points, net ending wealth was 1.346771 and net annualized arithmetic return was 6.677730%. These are hypothetical scenario costs, not verified fund costs.

### Reserve constraint

- The candidate's 20% reserve passes the actual 3% minimum.
- It passes an illustrative 20% minimum.
- It fails an illustrative 25% minimum.
- The benchmark's 0% reserve fails the 3%, 20%, and 25% thresholds.

### Turnover and issuer concentration fixtures

Hypothetical tests produced the following requirement statuses:

- Missing turnover evidence: UNKNOWN.
- 20% turnover fixture: PASS.
- 30% turnover fixture: FAIL.
- Missing issuer look-through: UNKNOWN.
- 7% issuer fixture: PASS.
- 9% issuer fixture: FAIL.
- Missing liquidity evidence: UNKNOWN.
- 95% redeemable fixture: PASS.
- 85% redeemable fixture: FAIL.

These fixture values demonstrate the existing check structure; they do not represent actual Meridian evidence.

## 7. Evidence limitations

I did not invent CPI, inflation, cost, calendar-year loss threshold, liquidity, settlement, turnover, or complete issuer-look-through data. The course-provided ETF price card states that the raw retrieval request and adjusted-price method were not preserved. It remains descriptive course-provided historical input, not independently verified point-in-time market data.

The existing official VT fact sheet provides a 3.3% Microsoft holding at the September 30, 2026 snapshot, but it does not establish complete issuer look-through for LQD or the foundation's 90% five-business-day redeemability requirement. DGS10 remains quarantined.

## 8. Final decision

The corporate baseline and locked changed-input values did not change. I continue to recommend that the committee **not authorize implementation or a pilot**. The separate system approval recommendation remains **DEFER / NOT APPROVED** because material mandate requirements remain unknown. I would reconsider implementation only after verified CPI and cost evidence supports the rolling five-year objective, the calendar-year loss threshold is supplied and executable, starting holdings and turnover are known, liquidity and settlement are demonstrated, complete issuer look-through is verified, and the FCFF/FCFE reconciliation is addressed.
