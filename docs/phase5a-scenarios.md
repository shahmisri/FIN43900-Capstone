# Phase 5A — Financial Stress-Test Infrastructure

**Status:** Infrastructure and lock template prepared. No changed-input
scenario, formal experiment, or experiment test was executed.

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
containing a student-authored AI-off prediction, selected input, original and
changed values, units, expected direction, expected decision effect, full
pre-run 40-character GitHub commit hash, and a student-authorship attestation.
It returns baseline/changed output, actual direction, portfolio impact/status,
investment-decision effect, system-approval effect, and a failure-diagnosis
field. It was not invoked in Phase 5A.

The lock template is
[`locked-changed-input.md`](locked-changed-input.md). Prediction and result
fields are blank. A complete lock is necessary but does not authorize an
experiment or satisfy the separate course approval requirements.

## Missing-evidence cross-component test

[`../tests/test_scenarios_cross_component.py`](../tests/test_scenarios_cross_component.py)
prepares two cases: absent MSFT-in-VT evidence and metadata that cites an
unrecognized source. Each case checks that the unchanged corporate FCFF
valuation remains available while integrated portfolio impact becomes UNKNOWN
and the committee gate returns DEFER / NOT APPROVED. This prepared test was not
executed. No test result is claimed.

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

## Lock-before-run command sequence

From the repository root (`/Users/misrishah/FIN43900-Fall2026`):

1. Open and fill only the prediction/selection/expected-effect fields in the
   template, using the student's own AI-off reasoning:

   ```bash
   code classrepo/TICKER-research/Capstone/docs/locked-changed-input.md
   ```

2. Before running any changed-input code, commit and push that locked prediction:

   ```bash
   git add classrepo/TICKER-research/Capstone/docs/locked-changed-input.md
   git commit -m "Lock student changed-input prediction"
   git push origin HEAD
   git rev-parse HEAD
   ```

3. Copy the full 40-character hash printed by `git rev-parse HEAD` into
   “Pre-run GitHub commit hash” in the record. Then commit and push that hash
   reference before executing any scenario:

   ```bash
   git add classrepo/TICKER-research/Capstone/docs/locked-changed-input.md
   git commit -m "Record pre-run prediction lock hash"
   git push origin HEAD
   ```

Do not run any changed-input function until the student has made and reviewed
the lock and both commits are available on GitHub. The prediction is not to be
drafted by ChatGPT.

These are instructions for a later student-controlled phase; no commit, push,
or scenario execution was performed for Phase 5A.

## AI interaction evidence preservation

The supplied `Capstone/docs/ai-prompt.txt` attachment contained the exact prompt
and is copied into
[`../outputs/live-ai-interaction-2026-12-07.json`](../outputs/live-ai-interaction-2026-12-07.json).
The prior on-disk generic review file remained blank; app code showed live
assessment and review details stored only in Streamlit `session_state`, with no
disk persistence. The student-reported model/date, validation status,
eight-review aggregate, and R1 correction are preserved as reported. The
actual raw response, complete validator report, and per-finding review entries
were not found and were not reconstructed. The provided correction is
identified as drafted with ChatGPT assistance and recorded by the student, not
as an AI-off student response.

## Verification scope

Only Python syntax for `scenarios.py` is checked in Phase 5A, as requested.
The stress-test functions and prepared cross-component tests are not run.
