# Locked Changed-Input Record

## 1. Experiment Information

**Date:** December 7, 2026

**System:** Integrated Corporate Valuation and Portfolio Risk Decision System — Meridian Foundation

**Selected Input:** FCFF growth assumptions

### Original FCFF Growth Rates

| Forecast Year | Original Growth Rate | Changed Growth Rate |
|---|---:|---:|
| Year 1 | 15% | 13% |
| Year 2 | 13% | 11% |
| Year 3 | 11% | 9% |
| Year 4 | 9% | 7% |
| Year 5 | 7% | 5% |

**Input Change:** A decrease of 2 percentage points in each forecast year's FCFF growth rate.

**Controlled Variables:** All other valuation assumptions, portfolio weights, reference prices, and holdings data remain unchanged.

## 2. Baseline Results

- FCFF intrinsic value: $197.71 per share
- Historical reference share price: $501.02
- VT portfolio allocation: 60%
- Microsoft weight within VT: 3.3%
- Indirect Microsoft equity exposure: 1.98%
- Hypothetical integrated portfolio impact: -1.1987%
- Investment recommendation: Do not authorize implementation or a pilot.
- System recommendation: DEFER.

## 3. Pre-Run Prediction

### Expected Change in FCFF Intrinsic Value

I expect Microsoft's intrinsic value per share to decrease because reducing the FCFF growth rates will lower projected future cash flows and terminal value.

### Expected Change in Integrated Portfolio Scenario Impact

I expect the hypothetical portfolio loss to increase because the lower intrinsic value will create a larger gap between Microsoft's historical market price and its calculated valuation. This will negatively affect the portfolio through its indirect Microsoft exposure in VT.

### Expected Effect on Investment Recommendation

I expect the investment recommendation to remain unchanged. The lower valuation would further support my existing recommendation not to authorize portfolio implementation or a pilot.

### Expected Effect on System Approval

I expect the system recommendation to remain DEFER because several mandate requirements and validation procedures remain unresolved. Completing this experiment alone would not establish that the system is ready for decision use.

### Financial Reasoning

My prediction is based on the discounted cash flow methodology used in Project 1. Holding all other assumptions constant, lower FCFF growth should reduce the present value of future cash flows.

Since the capstone connects Microsoft's calculated intrinsic value to Meridian Foundation's portfolio exposure, I expect this change to increase the hypothetical portfolio downside. This experiment will help me determine whether the two components are properly integrated and respond consistently to a change in a material financial assumption.

The two-percentage-point decrease is an illustrative stress assumption rather than a forecast of Microsoft's future performance.

## 4. Prediction Lock

- Pre-run GitHub commit hash: a0aa9ef47bff9949bf0ccd74b978930c69166e81
- GitHub commit URL: https://github.com/shahmisri/FIN43900-Capstone/commit/a0aa9ef47bff9949bf0ccd74b978930c69166e81
- Commit date and time: December 8, 2026, 11:38:47 AM EST
- Experiment execution date and time: December 8, 2026, 11:55:38 AM EST

The frozen GitHub commit contains the prediction wording above. Its lock-record
hash/URL/date fields were blank in that snapshot; the local copy had those
metadata fields filled. Local financial source and data blobs were compared
against the frozen commit and matched. No change was made to the prediction.

Execution method: called `fcff_growth_stress_test(-0.02, ...)` directly from
`scenarios.py` with the verified holdings evidence. The stricter
`run_locked_changed_input_experiment()` was not called because it requires an
explicit AI-off/student-authorship attestation. I did not make that
attestation.

## 5. Actual Results

| Metric | Baseline | Changed Input Result | Difference |
|---|---:|---:|---:|
| FCFF intrinsic value per share | $197.709905 | $182.669202 | -$15.040703 (-7.60746%) |
| Hypothetical MSFT convergence return | -60.5385% | -63.5405% | -3.0020 percentage points |
| Indirect MSFT equity exposure | 1.98% | 1.98% | 0.00 percentage points |
| Integrated portfolio scenario impact | -1.1987% | -1.2581% | -0.05944 percentage points |
| Investment recommendation | Do not authorize implementation or a pilot | Do not authorize implementation or a pilot | No change |
| System recommendation | DEFER / NOT APPROVED | DEFER / NOT APPROVED | No change |

## 6. Prediction Versus Actual Results

- Expected direction: FCFF intrinsic value down; hypothetical portfolio loss more negative; investment action and system DEFER unchanged.
- Actual direction: FCFF value decreased; hypothetical portfolio impact became more negative; exposure remained constant.
- Prediction matched actual results: Yes, for valuation, portfolio-impact, investment-action, and system-verdict direction.
- Actual investment decision effect: No change. Continue not authorizing implementation or a pilot.
- Actual system approval effect: No change. DEFER / NOT APPROVED because material mandate and decision-use requirements remain unresolved.

## 7. Failure Diagnosis

No valuation or integration calculation failure occurred. The runner was
intentionally bypassed because its required AI-off authorship attestation could
not be truthfully supplied. The underlying scenario function ran successfully;
the prediction was not rewritten.

## 8. Conclusion

The lower FCFF growth rates reduced calculated intrinsic value by $15.040703
per share (7.60746%) and increased the isolated hypothetical portfolio loss
from -1.1987% to -1.2581%. Indirect MSFT exposure stayed at 1.98%; only the
valuation-convergence return changed. The investment action and DEFER system
verdict remain unchanged. The result supports directional integration for this
one illustrative input change, not a forecast, expected return, total-portfolio
downside estimate, or authorization to implement.

This analysis is for educational purposes and does not constitute investment advice. The final analysis and committee recommendation are my responsibility.