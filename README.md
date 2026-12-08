# Integrated Corporate Valuation and Portfolio Risk Decision System: Meridian Foundation

## Disclosures

**AI-use disclosure:** AI assisted with the repository audit, adaptation and
verification work, implementation and testing of this capstone scaffold, and
preparation of source-grounded prompts and validation logic. The authenticated
Purdue model list was checked, but no chat completion or AI risk response was
requested during implementation. Offline AI tests use synthetic fixtures only.
No API credentials, market observations, holdings, model results, validation
evidence, prediction, or AI interaction were fabricated. The analysis,
interpretation, validation, and investment decision belong to the student.
This project is for education and is not investment advice.

The analysis, verification, interpretation, and investment decision belong to
the student. This educational project is not investment advice.

## Status

Phase 3 adds source-grounded AI risk assessment, output validation, and a
student-review gate. Phase 5A prepares separate FCFF-growth and FCFE-only
capex/margin stress-test functions and a blank changed-input lock template.
These stress-test functions have not been run. AI findings do not make
calculations or investment decisions. Required analyst stress-test coverage
remains outstanding, mandate requirements remain unresolved, and the
application does not authorize implementation. The student's AI-off prediction
and formal changed-input experiment remain unexecuted.

## Setup and launch

From the `classrepo/TICKER-research/Capstone` directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`, then run the
same installation and launch commands. Streamlit prints the local URL. Stop it
with Control+C.

The numerical dashboard works without credentials. Live risk assessment
requires a Purdue GenAI Studio API key. Copy `.env.example` to `.env` and set
`GENAI_API_KEY` locally; optionally set `GENAI_MODEL`, which defaults to the
documented preference `gpt-oss:120b`. `.env` is ignored and must never be
committed. The app checks model availability only when requested and never
silently substitutes a model.

## Reused Project 1 and Project 2 sources

- Project 1: `dcf.py`, `msft_proforma.py`, and `project1_reconciliation.py`.
- Project 1 peer-comparison input and median method: `comps.py`.
- Project 2: `FIN43900_Project2/portfolio_model.py`.
- Project 2 data: `etf_monthly_prices.csv`, `dgs10_observations.csv`, and their
  source data cards are copied into `data/` without editing observations.

The specific functions and adaptations are listed in
[`docs/reuse-and-repair.md`](docs/reuse-and-repair.md).

## Project reference values and mandate

Project 1 reported references retained for validation are dated 2026-09-01:
market price $501.02, FCFF value $197.71, FCFE value $116.94, comparable value
$371.30, and WATCH / DEFER. This is a historical research snapshot, not a
current December valuation. These are comparison references; the application
calculates model outputs independently.

The Project 2 candidate is BIL 10%, IEF 10%, LQD 20%, VT 60%. Its reported
training-assumption return and volatility are 6.58% and 9.99%. The prior
recommendation was not to authorize a pilot. The mandate is a seven-year
horizon, annual rebalancing, and CPI + 4% net of costs over rolling five-year
periods; benchmark 60% VT / 40% LQD; long-only/no leverage; 3% minimum reserve
(BIL and IEF); 90% redeemable within five business days; 8% maximum single
nonexempt-company exposure; and 25% annual turnover maximum without committee
approval. The calendar-year loss limit remains unresolved.

## Known limitations

- A Vanguard September 30, 2026 holdings snapshot reports MSFT at 3.3%, reviewed
  from the official fact sheet on December 7, 2026. Its exact publication date
  is unknown; availability was observed only on the review date. The holding
  weight is rounded to one decimal percentage point.
- The valuation-convergence result is hypothetical and isolated using the
  historical September 1 price; it is not an expected return, forecast, or
  probability-weighted estimate. A manual price shock is separate.
- Total company issuer concentration remains unknown because LQD bond exposure
  and complete issuer look-through are not included.
- The FCFF and FCFE models remain methodologically unreconciled.
- Project 2's return and volatility assumptions are classroom inputs, not
  independently supported forecasts. CPI, full transaction costs, ETF issuer
  look-through, liquidity/settlement evidence, starting holdings, and a turnover
  definition are missing.
- The DGS10 file contains only sparse observations, not a full point-in-time
  vintage history/backtest.
- `data/msft_risk_evidence.json` includes selected, verified FY2026 Microsoft
  disclosures, not a complete risk-factor corpus. Evidence is dated July 29,
  2026; source retrieval was checked December 7, 2026.
- The AI component validates output structure and provenance, not the semantic
  correctness of a risk interpretation. The student must review every finding.
- AI-required stress tests are identified but not executed; decision-use
  eligibility remains blocked. Mandate unknowns also remain blocking.
- Phase 5A capex and operating-margin scenarios use the FCFE pro-forma only.
  No FCFE-to-FCFF bridge is implemented, so those scenarios do not flow into
  the integrated portfolio calculation. The FCFF-growth path does use the
  existing FCFF DCF and integration method when explicitly called; it has not
  been executed.
- The genuine December 7 AI prompt and student-reported review summary are
  preserved in `outputs/live-ai-interaction-2026-12-07.json`. The raw model
  response and detailed per-finding review records were not found and were not
  reconstructed.
- The cross-component missing/invalid-holdings test is prepared but not run.
- No student-authored changed-input prediction has been created; the lock
  template remains blank.
- The authenticated model list included `gpt-oss:120b` on December 7, 2026;
  availability may change. No completion was sent during Phase 3 development.
- The baseline known-answer tests do not independently validate model
  assumptions or establish suitability. No formal changed-input experiment or
  AI-off prediction was created.
- This scaffold has not been approved for investment decisions.

See [`docs/phase2-verification.md`](docs/phase2-verification.md) for calculated
baseline comparisons, model assumptions, test results, and date/provenance
decisions. See [`docs/ai-component.md`](docs/ai-component.md) for the AI
protocol, source evidence, validation, and human-review requirements. See
[`data/source_manifest.csv`](data/source_manifest.csv) for the input and output
source record.
