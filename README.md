# Meridian Foundation Integrated Financial Analysis

**AI-use disclosure:** I used Purdue GenAI (`gpt-oss:120b`) on December 7,
2026, to analyze verified Microsoft disclosures and identify risk channels.
ChatGPT and GitHub Copilot supported code adaptation, implementation, testing,
documentation, and validation. The historical prompt and raw output are
preserved; this system does not delegate the investment decision to AI.

**I performed this analysis and made the recommendation as an undergraduate finance student;
this is educational work and not investment advice.**

## Project purpose

This capstone connects a Microsoft corporate valuation with Meridian
Foundation's ETF portfolio analysis. It is an educational decision-support
prototype for an undergraduate finance analyst and investment committee—not a trading system,
forecast engine, or approved investment product. Corporate value, portfolio
allocation, evidence quality, analyst review, and mandate checks are shown
separately so an unknown input cannot silently become an approval.

## Final committee position

- **Investment action:** Do not authorize implementation or a pilot.
- **System approval recommendation:** **DEFER**.
- **System approval status:** NOT APPROVED — material mandate requirements
  remain unknown.
- Analyst review of the three recorded stress scenarios was
  completed on December 8, 2026, at approximately 1:11 PM EST. This is a
  historical review of those scenarios; new sessions and new scenarios require
  fresh analyst review.

## Verified results

The corporate snapshot and reference price are dated September 1, 2026. They
are historical—not current market values.

| Result | Verified value |
|---|---:|
| FCFF DCF baseline | $197.709905/share |
| FCFE pro-forma baseline | $116.941667/share |
| Two-peer median P/E | $371.301818/share |
| Candidate allocation | BIL 10%, IEF 10%, LQD 20%, VT 60% |
| Model return / volatility | 6.58% / 9.99327% |
| BIL + IEF reserve | 20% |
| Indirect MSFT equity exposure through VT | 1.98% |
| Baseline isolated MSFT valuation-convergence impact | −1.19866% of portfolio |

The candidate return and volatility are classroom-assumption calculations;
they do not establish the actual CPI + 4% net-of-costs mandate. The convergence
scenario uses the September 1 reference price and is not an expected return,
price forecast, or estimate of total portfolio downside.

I corrected the historical portfolio methodology to annual rebalancing. On the full course-supplied sample, candidate gross historical arithmetic return changed from 6.637459% under monthly rebalancing to 6.690106% under annual rebalancing; volatility changed from 11.170487% to 11.111523%, and maximum drawdown changed from -21.233015% to -21.062096%. Benchmark results changed from 6.259082% return and 12.333546% volatility to 6.333542% and 12.348508%; maximum drawdown changed from -23.763318% to -23.800905%. These are historical sample estimates, not forecasts.

Phase 5B's illustrative sensitivities resulted in:

- FCFF growth rates reduced by 2 percentage points in each of five years:
  FCFF value $197.709905 to $182.669202/share (−7.60746%); isolated portfolio
  impact −1.19866% to −1.25810%.
- Each forecast-year capex increased by 10%: FCFE value $116.941667 to
  $94.706457/share (−19.01393%).
- Operating margin reduced by 2 percentage points in the existing FCFE
  pro-forma: FCFE value $116.941667 to $102.731360/share (−12.15162%).

Capex and operating-margin scenarios remain FCFE-only and are not passed into
the FCFF-based portfolio integration. None of these illustrative changes is a
forecast or AI-generated probability.

## Requirements and installation

**Python version tested:** CPython 3.14.4 in the clean-environment procedure.
Other versions may work but were not certified in this validation.

From the repository root, following the tested setup:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`, then run
`python -m pip install -r requirements.txt` and
`python -m streamlit run app.py`. Stop the local server with Ctrl+C.

The app's financial dashboard and preserved historical AI evidence work
without an API key. Live AI risk assessment is optional and user-triggered;
only pressing **Run live AI risk assessment** sends a completion request.
To enable it, copy `.env.example` to `.env` and set `GENAI_API_KEY` locally.
Optionally set `GENAI_MODEL`; the default is `gpt-oss:120b`. `.env` is ignored
by Git. Never place credentials in source code or share them.

For manual fallback, enter the actual model ID and actual interaction date,
paste the actual response, and choose **Validate manually supplied output**.
The same deterministic validator is applied. The app does not create a
successful assessment in place of real model output. The original December 7
interaction is shown from its saved record and is clearly labeled historical;
opening the app or displaying that evidence does not make a new API request.

## Application walkthrough

1. **Committee Dashboard** — investment action, separate system verdict,
   baseline corporate results, portfolio metrics, and historical review notice.
2. **Corporate Valuation** — FCFF DCF, FCFE pro-forma, comparable result, and
   methodology differences.
3. **Portfolio Analysis** — candidate/benchmark weights, classroom return and
   volatility, reserve, and mandate checks.
4. **Integrated Scenario Analysis** — isolated historical-price convergence
   and optional separate hypothetical manual price shock.
5. **Financial Stress Testing** — baseline/stressed inputs and values, dollar
   and percentage effects, supported portfolio impacts, and analyst coverage
   acknowledgements. A calculation does not check the review boxes. Historical
   acknowledgements do not transfer to later sessions.
6. **AI Risk Assessment** — saved genuine Purdue interaction, local validation,
   optional live or manual assessment, and human-review form.
7. **Validation and Audit** — dates, evidence cutoff, known unknowns, and
   decision status.

The local financial app reads the saved AI record and validates it using the
evidence guard. It does not claim that a historical replay is a new live
interaction.

## Project structure

- `app.py` — Streamlit application.
- `corporate.py` — adapted FCFF, FCFE, and comparable valuation methods.
- `portfolio.py` — adapted ETF portfolio metrics and mandate checks.
- `integration.py` — sourced MSFT/VT evidence handling, scenarios, and
  committee decision gate.
- `scenarios.py` — FCFF growth, FCFE capex, and FCFE operating-margin
  sensitivities.
- `ai_risk.py` — optional Purdue GenAI API, evidence-grounded prompt, output
  guard, and decision-use eligibility logic.
- `data/` — copied financial series, holdings evidence, source cards, and
  Microsoft risk excerpts.
- `outputs/` — preserved AI interaction, calculations, historical analyst
  review, test output, and machine-readable decision record.
- `tests/` — automated unit and integration tests.
- `docs/` — decision memo, validation/AI-use account, experiment record,
  clean-environment verification, and supporting phase documentation.

## Original code reuse

The capstone locally adapts Project 1's `dcf.py`, `msft_proforma.py`,
`project1_reconciliation.py`, and `comps.py` methods into `corporate.py`.
Selected Project 2 methods and mandate checks from
`FIN43900_Project2/portfolio_model.py` are adapted in `portfolio.py`. Relevant
Project 2 source data are copied into `data/`. The original Project 1 and
Project 2 files are not changed by this capstone.

## Validation

Run the full automated suite from the repository root:

```bash
python -m unittest discover -v
```

The final in-workspace suite executes **47 tests: 47 passed, 0 failed**. The earlier isolated-copy suite ran 36 tests and passed. I confirmed a successful cold clone
of the public GitHub repository on December 8, 2026: after correcting the
working directory and completing a fresh `requirements.txt` installation,
all 36 tests passed and Streamlit launched without an API key. The initial
dependency installation was interrupted, leaving pandas and Streamlit
unavailable; this was resolved by completing installation in a fresh virtual
environment. Exact terminal logs, clone commit, package versions, and time of
day were not supplied. `outputs/final-unittest-results.txt` contains the
actual in-workspace output; I confirmed the cold-clone outcome.

## Key documentation and records

- [Decision memo](docs/decision-memo.md)
- [Validation and AI use](docs/validation-and-ai-use.md)
- [Launch post draft](docs/launch-post.md)
- [Clean-environment verification](docs/clean-environment-verification.md)
- [Final financial repair](docs/final-financial-repair.md)
- [Portfolio sensitivity results](outputs/portfolio-sensitivity-results.json)
- [Phase 5B verification](docs/phase5b-verification.md)
- [Locked changed-input record](docs/locked-changed-input.md)
- [Stress-test results](outputs/stress-test-results.json)
- [Visible-output decision record](outputs/visible_output.json)
- [Historical analyst review](outputs/analyst-review-2026-12-08.json)
- [Preserved December 7 AI interaction](outputs/live-ai-interaction-2026-12-07.json)
- [Source manifest](data/source_manifest.csv)

## Known limitations

- Actual CPI + 4% net-cost objective compliance is not established.
- Calendar-year loss limit and breach procedure remain unresolved.
- Starting holdings and turnover, five-day liquidity/settlement, and full issuer
  look-through are missing. Total Microsoft issuer concentration is not verified.
- FCFF and FCFE are not economically reconciled. FCFE-only sensitivity values
  are not used in FCFF portfolio integration.
- Valuation/reference price is dated September 1, 2026; holdings are a
  September 30, 2026 snapshot whose exact publication date is unknown.
- ETF return/volatility assumptions are classroom inputs; the dataset is not a
  point-in-time trading backtest. DGS10 remains quarantined from investment
  decisions.
- AI risk excerpts are selected rather than comprehensive. Deterministic
  validation does not establish semantic correctness. Per-finding historical
  review entries are unavailable; I preserved the recorded aggregate review.
- I confirmed a GitHub cold clone on December 8, 2026. This does not
  establish that later local documentation edits were part of the cloned
  snapshot; see [clean-environment verification](docs/clean-environment-verification.md).

No portfolio implementation is authorized. The investment action is **do not
authorize implementation or a pilot**; the separate system recommendation is
**DEFER**.
