# Validation and AI Use

**AI-use disclosure:** I used Purdue GenAI (`gpt-oss:120b`) on December 7,
2026, to analyze verified Microsoft disclosures and identify risk channels.
ChatGPT and GitHub Copilot supported code adaptation, implementation, testing,
documentation, and validation. The historical prompt and raw output are
preserved; this system does not delegate the investment decision to AI.

**I performed this analysis and made this recommendation as an undergraduate finance student;
this is educational work and not investment advice.**

## 1. Source records and as-of boundaries

The proposed evidence cutoff is December 7, 2026. Inputs are mixed-date and do
not form a historical trading backtest:

| Input | Observation/reference date | Availability/retrieval boundary |
|---|---|---|
| Microsoft corporate valuation and historical price | 2026-09-01 | Project 1 reference; not current |
| ETF monthly price observations | 2021-10 through 2026-09 | Source download reported 2026-10-22 |
| VT holdings; Microsoft reported 3.3% | 2026-09-30 | Availability observed and retrieval documented 2026-12-07; exact publication date unknown |
| Microsoft FY2026 risk disclosures | 2026-07-29 | Retrieval/review observed 2026-12-07 |
| DGS10 sparse observations | 2026-09-30 through 2026-10-30 | Vintage/current-source notes in data card; quarantined from investment decisions |

Primary local records are [`data/source_manifest.csv`](../data/source_manifest.csv),
the ETF/DGS10/VT data cards, [`data/vt_holdings.json`](../data/vt_holdings.json),
and [`data/msft_risk_evidence.json`](../data/msft_risk_evidence.json). The
Microsoft excerpts are selected evidence, not a complete risk corpus.

## 2. Original Project 1 and Project 2 reuse

Project 1 code was adapted locally into `corporate.py`: `dcf.py`'s FCFF
`value_per_share`, `msft_proforma.py`'s pro-forma and FCFE calculations,
`project1_reconciliation.py`'s comparison logic, and `comps.py`'s two-peer
median method. Project 2's selected portfolio metrics, training assumptions,
mandate checks, and candidate allocation were adapted into `portfolio.py`.
Relevant Project 2 data were copied to `data/`. The original Project 1 and
Project 2 folders were not modified. See
[`docs/reuse-and-repair.md`](reuse-and-repair.md).

The FCFF and FCFE methods remain distinct. The FCFF method compounds the
starting FCFF by forecast growth and adds non-operating cash less debt; the
FCFE pro-forma explicitly forecasts operating and reinvestment drivers and
discounts equity cash flows. Their difference is not reconciled by matching
discount rates.

## 3. Financial calculation and baseline verification

The baseline known-answer tests compare outputs with Project 1/Project 2
references at stated rounding tolerances:

| Metric | Calculated | Reported reference | Result |
|---|---:|---:|---|
| FCFF value/share | $197.7099050414 | $197.71 | PASS |
| FCFE value/share | $116.9416668404 | $116.94 | PASS |
| Two-peer median P/E/share | $371.3018183872 | $371.30 | PASS |
| Candidate model return | 6.580000% | 6.58% | PASS |
| Candidate model volatility | 9.9932727372% | 9.99% | PASS |
| Reserve allocation | 20.0% | 20% | PASS |
| Allocation total | 100.0% | 100% | PASS |

Candidate weights are BIL 10%, IEF 10%, LQD 20%, VT 60%. I corrected the historical sample calculation to annual rebalancing at the first available month-end observation of each calendar year. On the full course-supplied sample, the previous monthly-rebalanced candidate result was 6.637459% return, 11.170487% volatility, and -21.233015% drawdown; the corrected annual-rebalanced result is 6.690106%, 11.111523%, and -21.062096%. The benchmark changed from 6.259082%, 12.333546%, and -23.763318% to 6.333542%, 12.348508%, and -23.800905%. The expected return
and volatility are classroom-assumption calculations, not supported forecasts
and not proof that CPI + 4% net of costs is met. The reserve classification is
not liquidity/settlement evidence.

The verified rounded VT holding gives **60% × 3.3% = 1.98%** indirect MSFT
equity exposure. The baseline hypothetical convergence return is
**$197.7099050414 / $501.02 − 1 = −60.53852041%**. Multiplying by the
exposure gives an isolated portfolio scenario impact of **−1.19866270%**.
This is not expected return, forecast, probability estimate, or total
portfolio downside.

## 4. Genuine Purdue GenAI interaction and review

The actual saved interaction is
[`outputs/live-ai-interaction-2026-12-07.json`](../outputs/live-ai-interaction-2026-12-07.json).
It records a live Purdue GenAI API interaction using **gpt-oss:120b** on
**December 7, 2026**. The original prompt and raw response are preserved
verbatim in the `exact_prompt` and `raw_ai_response` fields of that file; this
document links to the retained evidence rather than regenerating or
transcribing a substitute. Its original record marks details as partial:
aggregate review facts are preserved from the original account, and per-finding review entries
are unavailable.

The record reports **eight findings**, **seven accepted**, and **one
corrected**. The corrected finding was R1 and concerned distinguishing
capital expenditures from operating expenses. The correction summary is
retained; no unavailable exact historical wording, source entry, or per-finding
mapping is invented. I completed the semantic review recorded in the historical account; the prior record
states that the review entries were drafted with ChatGPT assistance and
recorded as my own review, not independently written AI-off.

The existing AI output guard validates schema, evidence IDs, exact quotations,
dates, controlled categories/drivers, numerical assumptions, decision
language, and instruction-override patterns. It helps validate provenance and
format; it cannot prove that a risk explanation is semantically correct or
financially material. A human must review the content. The saved response was
locally revalidated against the retained evidence during Phase 5B: the
deterministic validator returned valid for eight findings and required
coverage for FCFF growth, capex, and operating margin. This is a new local
validation of saved data, not a new live assessment or a recreated historical
validation report.

The app's live API is optional and user-triggered. Reading the preserved
historical record does not call the API or mark it as a new interaction. The
manual fallback requires the actual model ID, actual date, and an actual
pasted response, then applies the same guard. Credentials are not stored in
the repository.

### AI-use roles

- **Purdue GenAI, gpt-oss:120b:** qualitative analysis of the supplied,
  verified Microsoft evidence, identifying risk channels and qualitative
  stress-test coverage.
- **ChatGPT:** assisted repository audit, code adaptation and implementation,
  source-grounded prompts and validation logic, testing, and documentation.
  The Phase 5B experiment was explicitly run via the underlying scenario
  function; I do not claim an explicit AI-off or student-authorship attestation.
- **GitHub Copilot:** assisted software engineering, implementation,
  diagnostics, test execution, and documentation through the Copilot SDK in
  VS Code.
- **My role:** As an undergraduate finance student, I own financial interpretation,
  analyst review, recommendations, and the committee decision. AI did not create
  portfolio authorization.

## 5. Historical analyst stress-test review

On **December 8, 2026, at approximately 1:11 PM EST**, I completed all three
Streamlit analyst review acknowledgements:

1. FCFF growth stress-test review.
2. Capital-expenditure stress-test review.
3. Operating-margin stress-test review.

The app displayed “REVIEWED IN THIS SESSION” and the investment action
“Do not authorize implementation or a pilot,” system recommendation “DEFER,”
and “NOT APPROVED — material mandate requirements remain unknown.” I reported
that I exported a PDF; no PDF file was supplied to or retained in this
repository. [`outputs/analyst-review-2026-12-08.json`](../outputs/analyst-review-2026-12-08.json)
records the confirmation and its limits. The original checkboxes were
session-only. A later session or different scenario is not automatically
reviewed.

## 6. Complete Locked Changed-Input Record

The complete record, including the original prediction wording, actual results,
comparison, failure diagnosis, and conclusion, is preserved in
[`docs/locked-changed-input.md`](locked-changed-input.md). The prediction
wording was not rewritten after results were observed.

- Frozen pre-run GitHub commit:
  [a0aa9ef47bff9949bf0ccd74b978930c69166e81](https://github.com/shahmisri/FIN43900-Capstone/commit/a0aa9ef47bff9949bf0ccd74b978930c69166e81)
- Commit timestamp: December 8, 2026, 11:38:47 AM EST.
- Experiment execution: December 8, 2026, **11:55:38 AM EST**.
- The frozen snapshot's lock metadata fields were blank, while the local copy
  had values; the prediction wording matched. Before execution, local
  financial-code and data Git blob IDs matched the frozen commit tree.
- Method: directly executed `scenarios.fcff_growth_stress_test(-0.02, ...)`
  with verified holdings. The stricter locked runner was not used because it
  requires an explicit AI-off/student-authorship attestation; I make no such claim.

| Metric | Baseline | Changed | Difference |
|---|---:|---:|---:|
| FCFF value/share | $197.709905 | $182.669202 | −$15.040703 (−7.60746%) |
| Hypothetical MSFT convergence return | −60.53852% | −63.54054% | −3.00202 pp |
| Indirect MSFT equity exposure | 1.98% | 1.98% | unchanged |
| Isolated portfolio impact | −1.1986627% | −1.2581026% | −0.0594399 pp |

All expected directions matched: lower FCFF value, a more negative isolated
impact, and no change to investment action or system DEFER.

## 7. Cross-component failure validation

Both prepared tests passed: missing evidence and invalid source metadata left
corporate FCFF valuation available, but integration returned UNKNOWN for
Microsoft exposure and portfolio impact. No holdings weight was substituted.
The committee gate remained DEFER / NOT APPROVED and blocked implementation.
The verified holdings dataset was not altered. Actual test output is included
in [`outputs/final-unittest-results.txt`](../outputs/final-unittest-results.txt).

## 8. Three financial stress tests

All changes are illustrative assumptions, not forecasts or AI-generated
probabilities.

| Scenario | Changed input | Baseline value/share | Stressed value/share | Impact | Portfolio impact |
|---|---|---:|---:|---:|---|
| FCFF growth | Annual rates 15/13/11/9/7% → 13/11/9/7/5% | $197.709905 FCFF | $182.669202 FCFF | −$15.040703 / −7.60746% | −1.1986627% → −1.2581026% isolated |
| Capex | Each FY2027–FY2031 amount +10%: $120/125/130/135/140bn → $132/137.5/143/148.5/154bn | $116.941667 FCFE | $94.706457 FCFE | −$22.235209 / −19.01393% | Not estimated |
| Operating margin | Operating-expense ratio 21.2% → 23.2%, reducing margin by 2 pp | $116.941667 FCFE | $102.731360 FCFE | −$14.210307 / −12.15162% | Not estimated |

The capex and margin tests use the FCFE pro-forma, while portfolio
integration uses FCFF. No economically justified FCFE-to-FCFF bridge exists,
so no FCFE stress value was sent into portfolio integration.
[`outputs/stress-test-results.json`](../outputs/stress-test-results.json)
contains the machine-readable results.

## 9. Automated and clean-environment validation

The final in-workspace suite used:

```text
/usr/local/bin/python3 -m unittest discover -v
Ran 47 tests in 0.015s
OK
```

Result: **47 passed, 0 failed**. The saved result is
[`outputs/final-unittest-results.txt`](../outputs/final-unittest-results.txt).
Streamlit AppTest also passed with zero application exceptions; it rendered
seven tabs, including Financial Stress Testing, without an API key. The
historical AI interaction rendered and all review checkboxes remained
unchecked in the new session. The bare-mode test harness printed a
ScriptRunContext warning, not an app error. A local server smoke test returned
`ok` from `/_stcore/health` and HTTP 200 for the app page.

A separate local isolated-copy test used CPython 3.14.4 and dependencies
installed from `requirements.txt`. Subsequently, I confirmed a successful cold clone of the public
[FIN43900-Capstone GitHub repository](https://github.com/shahmisri/FIN43900-Capstone)
on December 8, 2026. I confirmed that the clone required correcting the
working directory after cloning inside the existing project folder; an
interrupted first dependency install left pandas and Streamlit unavailable.
After navigating to the correct clone, creating a fresh virtual environment,
and completing the requirements installation, all 36 tests passed and
Streamlit launched without an API key. Exact terminal logs, clone commit,
package versions, and time of day were not supplied, so they are not reported.
The procedure, initial failures, and confirmed outcome are recorded in
[`docs/clean-environment-verification.md`](clean-environment-verification.md).
This confirmation applies to the cloned repository as it existed at that
time; it does not establish that later local documentation edits were present
in that clone.

## 10. Errors, repairs, and remaining limitations

The selected workspace interpreter initially lacked `python-dotenv`; its
declared dependency was installed through the project requirements before the
Phase 5B full-suite run. The VS Code test runner initially failed to discover
the new test file, so the complete suite was run with standard-library
`unittest discover -v`. In my later GitHub cold-clone procedure, the first dependency installation was
interrupted and left pandas and Streamlit unavailable; I resolved this with a fresh
virtual environment and completed installation from `requirements.txt`.
Exact terminal logs were not supplied. The separate earlier AppTest
three-second timeout and successful longer-timeout retry are documented in
the clean-environment report.

Unresolved items remain: CPI + 4% net-cost compliance; calendar-year loss
limit; starting holdings and turnover; liquidity and settlement; complete
issuer look-through; FCFF/FCFE reconciliation; historical valuation staleness;
and detailed per-finding AI review records. The 6.58% return and 9.99327%
volatility are classroom assumptions. The VT holding is rounded and
date-limited. DGS10 remains quarantined. No investment implementation is
authorized; the system recommendation remains **DEFER**.
