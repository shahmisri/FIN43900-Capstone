# Phase 2 — Financial Model Verification, Data Integrity, and Integration

**Status:** Phase 2 verification complete; system is **not decision-ready** and
does not authorize implementation or a pilot.  
**Verification date:** December 7, 2026  
**Proposed committee evidence cutoff:** December 7, 2026, subject to source
availability verification. The Vanguard URL was reachable (HTTP 200) on that
date; this does not establish historical availability before retrieval.

## 1. Baseline calculations and reference comparison

The calculations below use the unchanged base assumptions in the adapted
Project 1 and Project 2 methods. Reference values are comparisons, not model
inputs that replace the calculations.

For dollar-per-share references reported to cents, PASS means the absolute
difference is no more than $0.0055/share. This allows for rounding to cents
with a small floating-point allowance. For portfolio return and volatility
reported to two decimal percentage points, PASS means an absolute difference
of no more than 0.005 percentage point. Exact allocation and reserve weights
are compared within `1e-12`.

| Metric | Actual calculated value | Project reference | Difference (actual − reference) | Tolerance | Result |
|---|---:|---:|---:|---:|---|
| FCFF DCF value/share | $197.7099050414 | $197.71 | −$0.0000949586 | $0.0055/share | PASS |
| FCFE pro-forma value/share | $116.9416668404 | $116.94 | +$0.0016668404 | $0.0055/share | PASS |
| Two-peer median P/E value/share | $371.3018183872 | $371.30 | +$0.0018183872 | $0.0055/share | PASS |
| Historical reference price (input, not a model calculation) | $501.02 | $501.02 | $0.00 | Exact recorded input | MATCH |
| Candidate expected return | 6.580000% | 6.58% | 0.000000 percentage point | 0.005 percentage point | PASS |
| Candidate volatility | 9.9932727372% | 9.99% | +0.0032727372 percentage point | 0.005 percentage point | PASS |
| Candidate reserve | 20.000000% | 20% | 0.000000 percentage point | `1e-12` fraction | PASS |
| Candidate allocation sum | 100.000000% | 100% | 0.000000 percentage point | `1e-12` fraction | PASS |

Valuation date and reference-price date remain **September 1, 2026**. The price
is a historical research reference, not a current December 2026 market quote.
The Project 1 recommendation remains the reported **WATCH / DEFER**; Phase 2
does not re-underwrite the recommendation using a current market price.

### Candidate versus benchmark

| Portfolio | BIL | IEF | LQD | VT | Model return | Model volatility | Reserve |
|---|---:|---:|---:|---:|---:|---:|---:|
| Constrained candidate | 10% | 10% | 20% | 60% | 6.5800% | 9.9933% | 20% |
| Benchmark | 0% | 0% | 40% | 60% | 6.8000% | 10.4614% | 0% |

These are calculations from Lab 14 training assumptions. They are not forecasts,
and 6.58% is not evidence that the actual CPI + 4% net-of-costs objective is met.
The candidate's 20% BIL/IEF reserve exceeds the 3% reserve minimum on this
classification; this does not prove the separate five-business-day liquidity
requirement.

## 2. FCFF/FCFE discrepancy investigation

The calculated values differ by **$80.7682382009/share** (FCFF less FCFE). They
are not averaged. The original methods use different cash-flow definitions and
operating/financing assumptions:

| Item | FCFF DCF | FCFE pro-forma |
|---|---|---|
| Starting basis | FY2026 FCFF $69,446.2199m | FY2026 revenue $331,839m and opening balance sheet |
| Five forecast rates | FCFF growth: 15%, 13%, 11%, 9%, 7% | Revenue growth: 12%, 11%, 10%, 9%, 8% |
| Operating and investment forecast | Applies the FCFF growth rates to starting FCFF | Explicit 68% gross margin, 21.2% operating expenses/revenue, depreciation at 12.3% of opening PP&E, 19.4% tax, capex $120bn–$140bn, inventory at five days, and other asset investment at 2% of revenue growth |
| Discount/terminal assumptions | WACC 10%; terminal growth 3% | Cost of equity 10%; terminal growth 3% |
| Equity bridge | Adds $76,843m non-operating cash and subtracts $40,294m debt | Discounts FCFE directly; no separate cash/debt bridge |
| Diluted shares | 7,453m | 7,453m |

Calculated forecast cash flows ($m):

| Fiscal year | FCFF | FCFE | FCFF less FCFE |
|---|---:|---:|---:|
| FY2027 | 79,863.2 | 26,635.0 | 53,228.1 |
| FY2028 | 90,245.4 | 39,032.5 | 51,212.8 |
| FY2029 | 100,172.4 | 51,409.6 | 48,762.8 |
| FY2030 | 109,187.9 | 63,545.0 | 45,642.8 |
| FY2031 | 116,831.0 | 75,129.9 | 41,701.1 |

| Present value/equity component ($m) | FCFF DCF | FCFE pro-forma |
|---|---:|---:|
| Explicit forecast cash flows | 369,566.4308 | 185,148.5860 |
| Terminal value | 1,067,416.4915 | 686,417.6569 |
| Equity value | 1,473,531.9223 | 871,566.2430 |

The FCFF model produces substantially higher annual cash flows under its
starting-FCFF growth path. The FCFE model uses explicit operating forecasts and
large capital expenditures, and its directly discounted equity cash flow does
not use the FCFF cash/debt bridge. The terminal values also differ materially.
Same discount/terminal rates do not make different cash-flow definitions and
forecast inputs equivalent.

The corrected FCFF start equals the recorded inputs:
`$182,935m operating cash flow + $2,459.2199m after-tax interest adjustment −
$115,948m capital expenditures = $69,446.2199m`. The Project 1 source record
states that the interest adjustment remains subject to verification. No source
model assumptions were altered in this phase.

## 3. Vanguard VT holdings verification

The official Vanguard fact sheet at the cited URL was independently retrieved
and parsed on December 7, 2026. It was a two-page PDF. Page 1 states “As of
September 30, 2026”; page 2 lists “Microsoft Corp. 3.3%” among holdings as a
percentage of total net assets. The document code is `F3141_092026`.

- Holdings observation date: **2026-09-30**.
- Reported weight: **3.3%**; decimal conversion **0.033**. No additional
  precision is implied.
- Source availability observed: **2026-12-07** (the source URL returned HTTP
  200 on that date).
- Retrieval and review: **2026-12-07**.
- Exact original publication date: **unknown**.
- PDF metadata creation timestamp: **2026-10-15 07:04:40**. This is not treated
  as the publication date.
- Proposed committee evidence cutoff: **2026-12-07**, subject to source
  availability verification.

The 3.3% observation was not replaced with a newer value. See
[`data/VT-holdings-data-card.md`](../data/VT-holdings-data-card.md) and
[`data/vt_holdings.json`](../data/vt_holdings.json).

## 4. Rebalancing repair and historical comparison

I corrected the historical portfolio implementation after the Project 2 review. The repaired calculation rebalances at the first available month-end observation of each calendar year, before that month's return, and allows weights to drift between rebalances. Starting wealth is 1.00 for maximum-drawdown calculations.

On the full 59-return course-supplied sample, the previous monthly-rebalanced candidate result was 6.637459% arithmetic return, 11.170487% volatility, and -21.233015% maximum drawdown. The corrected annual-rebalanced candidate result is 6.690106%, 11.111523%, and -21.062096%. The benchmark changed from 6.259082%, 12.333546%, and -23.763318% to 6.333542%, 12.348508%, and -23.800905%.

These results are gross historical sample estimates and do not change the 6.58% candidate or 6.80% benchmark classroom expected-return assumptions. Illustrative transaction-cost sensitivities and dynamic mandate evidence are documented in `final-financial-repair.md` and `portfolio-sensitivity-results.json`.

## 5. Date discipline and DGS10 treatment

The application and manifest retain separate date fields:

- Corporate valuation and Microsoft reference price: September 1, 2026.
- ETF monthly historical observations: October 2021–September 2026 (60 month-end
  prices, 59 monthly returns); source card reports a Yahoo Finance download on
  October 22, 2026.
- VT holdings snapshot: September 30, 2026.
- Vanguard source availability and retrieval observed: December 7, 2026.
- Exact fact-sheet publication date: unknown.
- Proposed committee evidence cutoff: December 7, 2026.

These inputs have mixed dates. The package does not present them as a historical
trading backtest or claim that all data were available at a historical decision
time. DGS10 remains quarantined from portfolio decisions; the copied file is a
sparse set of observations, not a complete point-in-time archive.

[`data/source_manifest.csv`](../data/source_manifest.csv) records the source,
date, transformation, status, and limitations for material inputs and calculated
baselines.

## 5. Corporate-portfolio integration and committee gate

Using the calculated FCFF DCF value (not the rounded reference result):

- Historical reference price: $501.02 on September 1, 2026; not current.
- Hypothetical convergence return: `$197.7099050414 / $501.02 − 1` =
  **−60.53852041%**.
- Effective MSFT equity exposure through VT: `60% × 3.3%` =
  **1.98% of portfolio**.
- Isolated scenario impact: `1.98% × −60.53852041%` =
  **−1.19866270% of portfolio**.

This is a hypothetical isolated valuation-convergence calculation, not an
expected return, forecast, probability-weighted estimate, total portfolio-risk
measure, or prediction that the price will converge. All other portfolio assets
are held unchanged. The separate manual price-shock option is independent of
the corporate valuation output.

The calculation estimates only MSFT equity exposure through VT. Total MSFT
issuer concentration remains unknown because LQD bond exposure and complete
look-through are not included.

The committee gate separates the provisional action from system status. Current
mandate status is **UNKNOWN**, the provisional action is **do not authorize
implementation or a pilot**, and system status is **NOT APPROVED — material
evidence remains unknown**. A scenario calculation does not clear a mandate
requirement or authorize an investment.

## 6. Unresolved limitations retained

- Actual CPI + 4% net-of-costs objective compliance.
- Calendar-year loss limit and breach process.
- Starting holdings and turnover calculation/definition.
- Fund liquidity and settlement verification.
- Complete issuer look-through, including LQD credit exposure.
- FCFF/FCFE reconciliation and unverified after-tax interest input.
- Historical valuation staleness relative to the proposed December cutoff.
- ETF price retrieval/adjustment methodology and independent source verification.
- No complete DGS10 vintage history; DGS10 is quarantined.
- No generative AI API, changed-input experiment, or AI-off prediction.

## 7. Automated test record

Command:

```bash
python -m unittest discover -s tests -v
```

Actual result on December 7, 2026: **Ran 13 tests; all 13 passed; 0 failures**.
The suite covers baseline FCFF, FCFE, comparable value, return, volatility,
reserve, weights, benchmark, mandate gating, valid and missing holdings evidence,
future-dated evidence, and invalid financial/integration
inputs. Tolerances are stated in Section 1. These tests are calculation and
input-validation checks, not independent validation of financial assumptions or
investment suitability.

## 8. Repairs performed

- Added finite-number, positive-share, growth, and discount/terminal-rate
  validation around reused corporate functions without changing base formulas.
- Rejected negative portfolio weights in the portfolio metric path; retained
  explicit mandate failure handling.
- Added evidence loading for the dated Vanguard record and fail-closed handling
  for missing or future-dated source evidence.
- Added separate valuation-convergence and manual price-shock calculations.
- Added a committee decision gate that cannot approve while material mandate
  evidence is unknown.
- Preserved the original Project 2 ETF and DGS10 CSV data unchanged.
- Added source manifest, holdings card, baseline known-answer tests, and this
  verification record.
