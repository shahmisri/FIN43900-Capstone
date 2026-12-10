# Decision Memo — Meridian Foundation Portfolio Review

**AI-use disclosure:** I used Purdue GenAI (`gpt-oss:120b`) on December 7,
2026, to analyze verified Microsoft disclosures and identify risk channels.
ChatGPT and GitHub Copilot supported code adaptation, implementation, testing,
documentation, and validation. The historical prompt and raw output are
preserved; this system does not delegate the investment decision to AI.

**I performed this analysis and made this recommendation as an undergraduate finance student;
this is educational work and not investment advice.**

**To:** Meridian Foundation Investment Committee  
**From:** Undergraduate Finance Student Analyst  
**Evidence cutoff:** December 7, 2026  
**Valuation/reference date:** September 1, 2026

## Committee decision and requested action

I recommend **not authorizing implementation or a pilot** of the constrained
candidate portfolio at this time. The system approval recommendation is
separately **DEFER** and its status is **NOT APPROVED — material mandate
requirements remain unknown**. These are distinct conclusions: the first is
the investment action I recommend; the second is the system's fail-closed
approval status. The historical analyst stress-test review was completed in a
Streamlit session on December 8, 2026, at approximately 1:11 PM EST, but does
not resolve mandate evidence gaps or authorize implementation.

## Mandate and portfolio

Meridian Foundation's mandate is a seven-year horizon with annual rebalancing
and an objective of CPI + 4% net of costs over rolling five-year periods. The
benchmark is 60% VT / 40% LQD. The constraints include long-only/no leverage,
at least 3% reserve in BIL and IEF, 90% redeemable within five business days,
an 8% maximum single nonexempt-company exposure, and a 25% annual turnover
limit absent committee approval. The calendar-year loss limit is unresolved.

The Project 2 constrained candidate is BIL 10%, IEF 10%, LQD 20%, VT 60%.
From the classroom inputs, its modeled arithmetic return is **6.58%**, modeled
volatility **9.99327%**, and BIL/IEF reserve **20%**. These are not supported
forward forecasts and do not establish CPI + 4% net-of-cost compliance. The
reserve classification also does not prove five-day liquidity. I corrected the
historical portfolio calculation to annual rebalancing. On the full
course-supplied sample, the candidate annual-rebalanced gross result is
**6.690106%** arithmetic return, **11.111523%** volatility, and **-21.062096%**
maximum drawdown; the benchmark is **6.333542%**, **12.348508%**, and
**-23.800905%**.

## Integration and corporate valuation

Project 1's Microsoft FCFF discounted-cash-flow model, FCFE pro-forma, and
two-peer median P/E method were adapted into the capstone's
[`corporate.py`](../corporate.py). Selected Project 2 portfolio metrics and
mandate checks were adapted into [`portfolio.py`](../portfolio.py). The
integration links calculated FCFF value to the sourced MSFT weight in VT; it
does not convert a single-company scenario into total portfolio risk.

Calculated Microsoft values are **$197.709905/share FCFF**, **$116.941667/share
FCFE**, and **$371.301818/share** using the two-peer median P/E. Project 1
comparison references were $197.71, $116.94, and $371.30, respectively, and
all passed the documented rounding tolerances. The FCFF and FCFE outputs differ
by approximately **$80.76824/share** and remain unreconciled. They use distinct
cash-flow definitions, forecast mechanics, financing treatment, and equity
bridges; I do not average them.

The September 30, 2026 Vanguard VT snapshot reports Microsoft at 3.3%, rounded
to one decimal percentage point. At a 60% VT allocation, indirect MSFT equity
exposure is **1.98%** (0.60 × 0.033). This is not total Microsoft issuer
concentration: LQD bond exposure and complete issuer look-through are missing.
The exact holdings fact-sheet publication date is unknown; availability and
retrieval were observed on December 7, 2026.

Using the historical September 1, 2026 Microsoft reference price of $501.02,
the FCFF value implies a hypothetical convergence return of **−60.53852%**.
Applied only to 1.98% indirect equity exposure, the isolated portfolio impact
is **−1.19866%**. This hypothetical sensitivity is not an expected return,
price forecast, probability-weighted estimate, or estimate of total portfolio
downside. All other assets are held unchanged in that calculation.

## Risk analysis and sensitivity findings

The retained December 7 Purdue GenAI interaction identified risk channels
involving AI infrastructure and capital intensity, cash-flow/business
uncertainty, cloud growth and demand, competition, and operating-margin
pressure. The saved record reports eight findings: seven accepted and one
corrected. The correction concerned the distinction between capital
expenditures and operating expenses. The raw response and prompt are retained;
I preserved the aggregate human-review summary, and detailed
per-finding review entries are unavailable. AI output supports review; it does
not set assumptions or make the recommendation.

In the locked FCFF experiment, each annual growth rate was reduced by two
percentage points, from 15%, 13%, 11%, 9%, 7% to 13%, 11%, 9%, 7%, 5%.
Intrinsic value fell to **$182.669202/share** (−$15.040703, or −7.60746%).
The hypothetical convergence return moved to −63.54054%, and the isolated
portfolio impact to −1.25810%; indirect exposure stayed 1.98%. The committed
prediction expected lower value, greater isolated downside, and no change to
the investment or system decision. These directions matched. To avoid a false
AI-off attestation, I executed the underlying scenario function directly, not
the strict locked runner.

Two additional illustrative, not forecast, sensitivities used the separate
FCFE model:

- Increasing each forecast year's capex by 10% changed FCFE value from
  $116.941667 to **$94.706457/share** (−19.01393%).
- Reducing operating margin by two percentage points, implemented by
  increasing the operating-expense ratio from 21.2% to 23.2%, changed FCFE
  value to **$102.731360/share** (−12.15162%).

I did not pass these FCFE results into the FCFF-based portfolio calculation
because no economically justified FCFE-to-FCFF reconciliation is available.

The missing/invalid Microsoft holdings evidence tests preserved corporate
valuation while making integrated MSFT exposure and portfolio impact UNKNOWN.
They did not substitute a holdings weight and the committee gate returned
DEFER / NOT APPROVED.

## Recommendation, reversal triggers, and limitations

I would reconsider a pilot only after the committee receives and verifies:

1. A defined calendar-year loss limit and breach process.
2. CPI series, rolling five-year net-of-cost projections, and full cost
   estimates that test the actual CPI + 4% objective.
3. Current starting holdings, an agreed turnover calculation, and
   implementation/settlement evidence for the 90% liquidity requirement.
4. Complete issuer look-through, including LQD holdings, demonstrating
   compliance with the 8% limit.
5. A current, date-aligned Microsoft valuation and holdings snapshot, with
   appropriate source availability evidence.
6. A documented, economically consistent FCFF/FCFE reconciliation or an
   explicit committee decision about which valuation method governs.
7. Reproducible validation showing evidence failures continue to block
   integration and committee approval.

If verified look-through breaches the issuer limit, if the portfolio fails a
checkable mandate rule, or if source validation fails, the proposal should be
revised or rejected rather than approved. Until the unknowns are resolved, the
requested action is no implementation or pilot and the system verdict remains
DEFER. DGS10 remains quarantined from investment decisions.

## Sources

The decision is based on the adapted Project 1/Project 2 code and data in this
repository, the official Vanguard VT fact sheet record, and selected Microsoft
FY2026 disclosures. See the [source manifest](../data/source_manifest.csv),
[Phase 2 baseline verification](phase2-verification.md),
[Phase 5B verification](phase5b-verification.md),
[stress-test outputs](../outputs/stress-test-results.json), [portfolio sensitivity results](../outputs/portfolio-sensitivity-results.json), [final financial repair record](final-financial-repair.md), and the [preserved
Purdue interaction](../outputs/live-ai-interaction-2026-12-07.json). The frozen
pre-run prediction commit is
[a0aa9ef47bff9949bf0ccd74b978930c69166e81](https://github.com/shahmisri/FIN43900-Capstone/commit/a0aa9ef47bff9949bf0ccd74b978930c69166e81).
