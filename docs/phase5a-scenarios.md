# Phase 5A — Financial Stress-Test Infrastructure

**Status:** The infrastructure was prepared in this historical phase, but no
changed-input scenario or formal experiment was executed in Phase 5A.

## Model paths

[`../scenarios.py`](../scenarios.py) exposes:

- `fcff_growth_stress_test()` — changes the existing FCFF DCF's supported
  parallel `growth_shift` input. When explicitly called, the changed calculated
  FCFF intrinsic value is passed into the existing
  `valuation_convergence_scenario()` with historical price and dated VT
  holdings evidence. Missing or invalid holdings evidence leaves the portfolio
  impact UNKNOWN. The value is not a forecast or expected return.
- `capex_stress_test()` — changes the five annual capex inputs in the existing
  FCFE pro-forma only.
- `operating_margin_stress_test()` — models a margin change by changing the
  existing pro-forma operating-expense-to-revenue ratio, with gross margin and
  depreciation assumptions fixed. The resulting operating margin is therefore
  not a direct FCFF adjustment.

The capex and operating-margin paths calculate FCFE only. No FCFE-to-FCFF
bridge is available that preserves the distinct capital structure, financing,
tax, reinvestment, and cash/debt definitions of these models. Consequently,
neither change is transmitted to the integrated FCFF portfolio scenario; its
portfolio impact is `None` and explicitly labeled NOT ESTIMATED. The unchanged
FCFF result remains the input to existing portfolio integration.

## Controlled experiment interface

`run_locked_changed_input_experiment()` accepts only a complete lock record
requiring a prediction, selected input, original and changed values, units,
expected direction, expected decision effect, full pre-run 40-character GitHub
commit hash, and an explicit student-authorship attestation.
It returns baseline/changed output, actual direction, portfolio impact/status,
investment-decision effect, system-approval effect, and a failure-diagnosis
field. It was not invoked in Phase 5A.

The locked record is preserved in
[`locked-changed-input.md`](locked-changed-input.md). Phase 5B later populated
its prediction and actual-result fields and verified the frozen pre-run commit.
A complete lock does not by itself authorize implementation or satisfy the
course's decision requirements.

## Missing-evidence cross-component test

[`../tests/test_scenarios_cross_component.py`](../tests/test_scenarios_cross_component.py)
provides two cases: absent MSFT-in-VT evidence and metadata that cites an
unrecognized source. Each case checks that the unchanged corporate FCFF
valuation remains available while integrated portfolio impact becomes UNKNOWN
and the committee gate returns DEFER / NOT APPROVED. Phase 5B executed both
cases successfully.

## Committee verdict

`committee_decision_gate()` now returns one of:

- **APPROVE** — all supplied system checks pass; human committee authorization
  is still required and the system itself does not authorize investment.
- **REVISE** — integrated scenario or AI review/coverage is incomplete.
- **DEFER** — one or more material mandate checks remain unknown.
- **REJECT** — a checkable mandate rule fails.

An unknown mandate status always returns DEFER and a do-not-authorize action.
The current mandate still has unknown material requirements; no implementation
or pilot is authorized.

## Lock-before-run procedure (historical Phase 5A instruction)

The original procedure required the prediction to be committed to GitHub
before scenario execution. Phase 5B later verified frozen commit
`a0aa9ef47bff9949bf0ccd74b978930c69166e81` and executed the underlying
scenario function without an AI-off authorship attestation. The original
prediction wording remains in
[`locked-changed-input.md`](locked-changed-input.md). Phase 7 makes no commit
or push and does not change the frozen GitHub snapshot.

## AI interaction evidence preservation

The supplied `Capstone/docs/ai-prompt.txt` attachment contained the exact prompt
and is copied into
[`../outputs/live-ai-interaction-2026-12-07.json`](../outputs/live-ai-interaction-2026-12-07.json).
The prior on-disk generic review file remained blank; app code showed live
assessment and review details stored only in Streamlit `session_state`, with no
disk persistence. I preserved the model/date, validation status,
eight-review aggregate, and R1 correction as recorded. The
actual raw response is preserved in the JSON record and
[`ai-raw-output.txt`](ai-raw-output.txt). The contemporaneous complete
validator report and per-finding review entries were not found and were not
reconstructed. The provided correction is
identified as drafted with ChatGPT assistance and recorded as my own review,
not as an independently authored AI-off response.

### Phase 5B evidence update

Subsequent inspection of the retained interaction JSON found its saved
`raw_ai_response` field. Phase 5B displayed that original saved response
without regenerating it and locally revalidated it against the retained
evidence. I preserved the aggregate human-review summary, and
detailed per-finding review entries remain unavailable.

## Verification scope

Phase 5A checked Python syntax only; the stress-test functions and prepared
cross-component tests were not run in that phase. Phase 5B later executed the
requested sensitivities and failure tests; see
[`phase5b-verification.md`](phase5b-verification.md).
