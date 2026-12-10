# Phase 5B — Stress Testing and Cross-Component Verification

**Execution date:** December 8, 2026  
**Evidence cutoff:** December 7, 2026  
**Status:** Calculations, automated tests, and the historical analyst
analyst review acknowledgements are complete. The system does not authorize
implementation; a new session or new scenario requires fresh review.

## 1. Frozen pre-run snapshot and local integrity

- Frozen GitHub commit:
  [`a0aa9ef47bff9949bf0ccd74b978930c69166e81`](https://github.com/shahmisri/FIN43900-Capstone/commit/a0aa9ef47bff9949bf0ccd74b978930c69166e81)
- GitHub commit timestamp: December 8, 2026, 11:38:47 AM EST.
- The frozen `docs/locked-changed-input.md` contains the same prediction wording
  retained in the local record. The local copy had the commit hash, URL, and
  date fields filled; those metadata fields were blank in the frozen file.
- Before experiment execution, Git blob IDs for the local financial logic
  (`ai_risk.py`, `app.py`,
  `corporate.py`, `integration.py`, `portfolio.py`, `scenarios.py`), financial
  inputs under `data/`, pre-existing tests, and requirements were compared
  with the tree at the frozen commit. All matched exactly. No financial-code
  or financial-data differences were found at that point. The Phase 5B test
  was added afterward. Later Phase 5B edits to `app.py` are presentation,
  saved-evidence display, and analyst-review controls; the valuation and
  integration formulas were not changed.
- The local `.git` directory had no resolvable `HEAD` and no configured remote.
  Snapshot verification therefore used the GitHub commit/tree and local Git
  blob hashes; no local commit or push was created.

## 2. Changed-input experiment

The experiment was executed at **December 8, 2026, 11:55:38 AM EST** by calling
`scenarios.fcff_growth_stress_test(-0.02, msft_holding_evidence=...)` directly.
The verified holdings record was passed unchanged. The locked
`run_locked_changed_input_experiment()` was not called because it requires a
explicit AI-off/student-authorship attestation. I do not certify an AI-off
authorship claim.
The committed prediction was left verbatim.

FCFF growth was the only changed financial assumption. Portfolio weights, the
recorded historical reference price, holdings data, and all other valuation
assumptions remained unchanged.

| Metric | Baseline | Changed | Difference |
|---|---:|---:|---:|
| FCFF annual growth, FY2027–FY2031 | 15%, 13%, 11%, 9%, 7% | 13%, 11%, 9%, 7%, 5% | −2 pp each year |
| FCFF intrinsic value/share | $197.709905 | $182.669202 | −$15.040703 / −7.60746% |
| Hypothetical MSFT convergence return | −60.53852% | −63.54054% | −3.00202 pp |
| Indirect MSFT equity exposure | 1.98% | 1.98% | unchanged |
| Isolated portfolio scenario impact | −1.1986627% | −1.2581026% | −0.0594399 pp |

The reported VT weight was 60% of the portfolio and the verified MSFT-in-VT
weight was 3.3%, giving 1.98% indirect MSFT equity exposure. The hypothetical
portfolio impact is an isolated valuation-convergence sensitivity using the
September 1, 2026 historical reference price of $501.02; it is not an expected
return, price forecast, probability-weighted result, or estimate of total
portfolio downside.

### Prediction versus actual

The preserved prediction expected lower FCFF value, a more negative
hypothetical portfolio impact, no change to the investment action, and a
continued DEFER system verdict. All four expected directions matched the
observed results. The investment action remains **do not authorize
implementation or a pilot**. The system verdict remains **DEFER / NOT
APPROVED** because material mandate and decision-use requirements remain
unresolved. No calculation or integration failure occurred. The execution
method differed from the strict runner only to avoid making an unsupported
AI-off authorship attestation.

## 3. Remaining financial stress tests

Both scenarios below are illustrative sensitivities, not forecasts or
AI-generated probabilities.

### Capital expenditure

Each FY2027–FY2031 capex input was multiplied by 1.10. The five inputs changed
from **$120,000m, $125,000m, $130,000m, $135,000m, and $140,000m** to
**$132,000m, $137,500m, $143,000m, $148,500m, and $154,000m**. All other
FCFE-pro-forma inputs were held at baseline.

- Baseline FCFE valuation: **$116.941667/share**.
- Stressed FCFE valuation: **$94.706457/share**.
- Difference: **−$22.235209/share (−19.01393%)**.
- Portfolio impact: **not estimated**.

### Operating margin

The existing FCFE pro-forma expresses operating expenses as a fraction of
revenue. Increasing this ratio from **21.2% to 23.2%** lowers the
operating-income margin by 2 percentage points while leaving gross margin
(68%), the depreciation-rate assumption (12.3% of opening PP&E), and other
inputs unchanged. Taxes and resulting FCFE are then recalculated by the
existing model.

- Baseline FCFE valuation: **$116.941667/share**.
- Stressed FCFE valuation: **$102.731360/share**.
- Difference: **−$14.210307/share (−12.15162%)**.
- Portfolio impact: **not estimated**.

The capex and margin tests use an FCFE pro-forma, while portfolio integration
uses the distinct FCFF DCF. No economically justified FCFE-to-FCFF bridge is
available; therefore neither stressed FCFE value is fed into the integrated
portfolio scenario. The two valuation methods differ in cash-flow definition,
forecast mechanics, financing treatment, and cash/debt bridge. Their results
must not be averaged or substituted for one another.

## 4. Cross-component holdings-evidence failure test

The prepared missing-evidence and invalid-source test cases both passed:

- Corporate FCFF valuation remained available at **$197.709905/share**.
- Integrated MSFT equity exposure became **UNKNOWN**.
- Integrated portfolio scenario impact became **UNKNOWN**.
- No holding weight was substituted when evidence was absent or invalid.
- The committee gate returned **DEFER / NOT APPROVED** and a do-not-authorize
  action while mandate status was unknown.
- The verified `data/vt_holdings.json` file was not altered.

## 5. Genuine December 7 Purdue GenAI interaction

The app reads the retained record at
[`outputs/live-ai-interaction-2026-12-07.json`](../outputs/live-ai-interaction-2026-12-07.json)
and displays its saved prompt and response without sending a new API request.
The record identifies a live Purdue GenAI API assessment using
`gpt-oss:120b` on December 7, 2026. Its aggregate human-review status is
preserved from my historical review record: **eight findings, seven accepted, one corrected**. The
correction concerned the distinction between capital expenditures and
operating expenses. No original response or wording was regenerated.

The preserved raw response was locally revalidated against the saved evidence
using the existing deterministic validator: valid, eight findings, with
required coverage for FCFF growth, capital expenditure, and operating margin.
This is a Phase 5B local validation result, not a claim about a new AI
interaction. Detailed per-finding human-review entries remain unavailable.
The app leaves the three coverage acknowledgements unchecked by default and
does not treat a completed calculation as completed analyst review.

## 6. Automated validation and Streamlit smoke test

- Complete command: `/usr/local/bin/python3 -m unittest discover -v`
- Result: **36 tests run, 36 passed, 0 failed**.
- Actual test output is saved in
  [`outputs/final-unittest-results.txt`](../outputs/final-unittest-results.txt).
- Streamlit AppTest smoke: **passed** with no app exceptions; seven tabs
  rendered, including Financial Stress Testing, and the default run exposed
  four checkboxes (three analyst coverage acknowledgements plus the separate
  manual price-shock control). The test harness printed its bare-mode
  `ScriptRunContext` warning; no application exception resulted.
- The new stress-testing panel shows baseline and changed assumptions,
  baseline/stressed valuation, dollar and percentage impact, supported
  portfolio impact, and decision effect. Deprecated
  `use_container_width` arguments were replaced with `width="stretch"`.
- Pylance diagnostics for `app.py` and the added stress-test unit tests
  reported no errors.

## 7. Errors encountered and repairs

- The selected Python interpreter initially lacked `python-dotenv`, which is
  declared in `requirements.txt`. Importing the existing AI module failed;
  the declared dependency was installed in the configured interpreter. The
  saved-response validator, full suite, and app smoke then ran successfully.
- The VS Code `runTests` tool did not discover tests for the newly added file.
  The complete requested suite was executed with Python's standard
  `unittest discover -v`, which discovered and passed all 36 tests; its actual
  output was captured.
- No changes to the verified financial model or holdings dataset were needed.
  No API credentials were read or exposed, and no new Purdue API request was
  made.

## 8. Committee status and unresolved limitations

The candidate allocation remains BIL 10%, IEF 10%, LQD 20%, VT 60%, with
classroom-assumption expected return **6.58%**, volatility **9.99327%**, and
reserve **20%**. These metrics do not establish mandate suitability.

The investment action remains **do not authorize implementation or a pilot**.
The separate system approval recommendation is **DEFER / NOT APPROVED**, not
APPROVE. No automatic approval is performed.

Material limitations remain:

- CPI + 4% net-of-costs objective compliance.
- Calendar-year loss limit and breach procedure.
- Starting holdings and turnover measurement.
- Five-business-day liquidity and settlement verification.
- Complete issuer look-through, including LQD bond exposure.
- FCFF/FCFE reconciliation.
- Staleness of the September 1, 2026 historical valuation/reference price.
- Sparse DGS10 observations; DGS10 remains quarantined from investment
  decisions.
- AI review evidence is aggregate and preserved from my historical account; per-finding review
  entries are not available.
- Stress-test coverage still requires analyst review and does not authorize
  implementation.

See [`outputs/stress-test-results.json`](../outputs/stress-test-results.json)
for machine-readable calculation outputs and
[`outputs/visible_output.json`](../outputs/visible_output.json) for the
baseline/committee record.
