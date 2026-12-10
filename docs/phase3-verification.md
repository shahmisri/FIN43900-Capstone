# Phase 3 — GenAI Risk Component Verification

**Verification date:** December 7, 2026  
**Status:** Implementation and offline verification complete; no actual AI
completion, analyst semantic review, altered-input experiment, or investment
approval was performed.

## Source evidence review

The official Microsoft Investor Relations FY2026 Annual Report/Form 10-K page
and FY2026 Q4 earnings release were independently retrieved and inspected on
December 7, 2026. Both are dated July 29, 2026, before the proposed
December 7 committee evidence cutoff. Availability and retrieval were observed
on the cutoff date itself; no earlier page-availability date is claimed. The
report's FY2026 Form 10-K locator
and date were also present in the existing Project 1 source records.

Verified excerpts are retained verbatim in
[`../data/msft_risk_evidence.json`](../data/msft_risk_evidence.json) and
summarized in [`../data/source_manifest.csv`](../data/source_manifest.csv).
They cover:

- AI/cloud capital expenditures, operating costs, and potential margin effects
  (Item 1A Risk Factors and Item 7, Other Planned Uses of Capital).
- Datacenter dependencies on permitted land, energy, networking, servers, and
  components (Item 1A Risk Factors).
- Competition from software, global, web/mobile, AI-first, and local
  application companies (Item 1, Business — Competition).
- FY2026 gross-margin pressure related to AI infrastructure and product usage
  (Item 7, Management's Discussion and Analysis).
- Macroeconomic and geopolitical uncertainty (Item 1A Risk Factors).
- Reported Azure and Microsoft Cloud growth (FY2026 Q4 earnings release).

The report page was accessible through Microsoft Investor Relations. The SEC
archive URL returned access denial during the earlier retrieval attempt; no
quotes were taken from that unavailable endpoint. No later filing or
post-cutoff disclosure was included. Historical growth figures are not treated
as forecasts.

## Purdue API verification

On December 7, 2026, an authenticated GET to
`https://genai.rcac.purdue.edu/api/models` returned HTTP 200 and listed
`gpt-oss:120b` for the configured account. This is a point-in-time model-list
check; availability can change. No chat-completion request was made while
implementing or testing Phase 3. No actual model response exists in this
verification record.

The app's completion call is opt-in. The numerical dashboard does not require
credentials. The check and completion pathways keep credential values out of
messages, logs, and documentation.

## Baseline preservation and implementation

The Project 1 and Project 2 baseline functions and source observations were
not modified. Phase 3 added a bounded qualitative-output schema, evidence
quotation/date checks, controlled driver and risk category vocabularies,
restricted-number and investment-direction checks, injection-pattern checks,
and shared validation for live and manually pasted output.

Validated findings map to required analyst review categories: FCFF growth,
operating margin, capital expenditure, and discount-rate sensitivity. These
are coverage requirements only. Phase 3 does not execute changed-input
scenarios or provide a way to mark stress-test coverage complete. AI review
cannot override any failed or unknown mandate requirement.

## Automated tests

Final command:

```bash
python -m unittest discover -s tests -t . -v
```

Final result: **31 tests ran; all passed** (`Ran 31 tests in 0.014s`, `OK`).
The suite includes the Phase 2 baseline and evidence checks plus offline AI
fixtures for valid structure, invalid JSON, missing fields, invented evidence,
fabricated quotes, unsupported drivers, unauthorized numerical assumptions,
future-dated sources, instruction override, missing credentials, bounded API
failure behavior, human-review blocking, and mandate non-override. Every
synthetic response is labeled as a test fixture; none is a real AI response.

The first full CLI run had 29 passes and one failure because a test assertion
compared the decision-gate text case-sensitively. The assertion was corrected
to normalize case, and the complete suite was rerun successfully. A later
availability-date guard test was added, bringing the final run to 31 passing
tests. The VS Code
test runner did not discover these `unittest` cases directly; Python's
`unittest discover` command above is the recorded runner.
The actual verbose output is retained in
[`../outputs/phase3-unittest-results.txt`](../outputs/phase3-unittest-results.txt).

## Streamlit smoke test

`streamlit.testing.v1.AppTest` loaded `app.py` with `GENAI_API_KEY` blank and
no API button activated.
Observed result: zero application exceptions; one title; all six section
headers were present; live-assessment and manual-validation buttons were
present. The six sections are Committee Dashboard, Corporate Valuation,
Portfolio Analysis, Integrated Scenario Analysis, AI Risk Assessment, and
Validation and Audit.

Streamlit emitted non-fatal AppTest context and `use_container_width`
deprecation warnings. No functional repair was needed for the smoke test. This
is a local application smoke test, not a full cold-clone test.

## Remaining limitations

- At the time of this historical Phase 3 record, no live assessment, genuine
  manual AI interaction, or analyst challenge and semantic review had occurred;
  the interaction-review record remained blank. A genuine Purdue interaction
  was preserved later and is documented in the Phase 5B and validation records.
- AI output validation establishes format, provenance, and policy constraints,
  not whether an interpretation is economically sound.
- Required AI-identified stress tests remain unexecuted and block decision use.
- Actual CPI + 4% net-cost compliance, calendar-year loss limit, starting
  holdings/turnover, liquidity/settlement, complete issuer look-through, and
  FCFF/FCFE reconciliation remain unresolved.
- The September 2026 valuation remains stale for a current investment decision;
  mixed-date analysis is not a historical backtest.
- The system remains not decision-ready and does not authorize implementation
  or a pilot.
