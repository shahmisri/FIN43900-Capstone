**AI-use disclosure:** I used Purdue GenAI (`gpt-oss:120b`) on December 7,
2026, to analyze verified Microsoft disclosures and identify risk channels.
ChatGPT and GitHub Copilot supported code adaptation, implementation, testing,
documentation, and validation. The historical prompt and raw output are
preserved; this system does not delegate the investment decision to AI.

**I performed this analysis and made this recommendation as an undergraduate finance student;
this is educational work and not investment advice.**

## Building an evidence-gated financial analysis system

For my FIN 43900 capstone, I built a corporate valuation and portfolio-risk
prototype for a fictional Meridian Foundation committee. I wanted to connect
company valuation to portfolio discussion without treating one model output as
the whole risk picture.

The project brought together work from two earlier assignments. From Project 1,
I adapted the Microsoft FCFF discounted-cash-flow model, the FCFE pro-forma, and
the comparable-company valuation. From Project 2, I adapted ETF allocation,
portfolio return and volatility calculations, and mandate checks. I kept the
methods distinct and preserved the original files. The capstone links
Microsoft's FCFF value to its reported weight inside Vanguard Total World
Stock ETF (VT), not as a direct portfolio forecast.

That connection made the indirect exposure easier to explain. The candidate
portfolio allocates 60% to VT, and the dated holdings snapshot reports
Microsoft at 3.3% of VT. Multiplying those inputs gives 1.98% indirect
Microsoft equity exposure. The holdings percentage is rounded, and it is not
total Microsoft issuer concentration: possible Microsoft bonds held through
LQD and full issuer look-through were not available.

I also corrected the historical portfolio method to annual rather than monthly
rebalancing. On the full available course-supplied sample, my corrected candidate
result is 6.690106% arithmetic return, 11.111523% volatility, and -21.062096%
maximum drawdown. The benchmark result is 6.333542%, 12.348508%, and -23.800905%
respectively. I kept these historical estimates separate from the 6.58% and
6.80% classroom expected-return assumptions.

The baseline FCFF DCF result is $197.71 per share, while the FCFE pro-forma
result is $116.94 and the two-peer median P/E result is $371.30. FCFF and FCFE use different cash-flow definitions and
forecast mechanics, and are not reconciled here. The September 1, 2026
reference price is historical, not a current quote.

I also integrated one deliberately narrow hypothetical scenario. Comparing
the $197.71 FCFF value with the historical $501.02 share-price reference gives
a valuation-convergence return of about −60.54%. Applied only to 1.98% indirect
equity exposure, the isolated portfolio impact is about −1.20%. That is not an
expected return, a price prediction, or an estimate of total portfolio
downside. It holds the other portfolio assets unchanged and should be
interpreted only as a sensitivity.

Generative AI contributed meaningful analytical work by identifying
disclosure-based risk channels from the supplied Microsoft evidence. The
preserved Purdue interaction used `gpt-oss:120b` on December 7, 2026, and the
saved record contains the original prompt and raw output. I preserved the
recorded review of eight findings: seven accepted and one corrected. The
correction concerned the distinction between capital expenditures and
operating expenses. The raw output is preserved rather than regenerated.

AI output still needed controls. The application checks whether the response
has the expected structure, uses known evidence identifiers, quotes source
text, and avoids unsupported numerical assumptions or investment directions.
Those checks cannot prove semantic correctness, so human review remained
necessary. I completed the three stress-test acknowledgements on December 8.
Because they were session-only, I recorded them as historical evidence, not as
future review.

The changed-input experiment tested whether the components responded
consistently when FCFF growth was reduced by two percentage points in each of
five forecast years. The calculated value moved from $197.71 to $182.67 per
share. The isolated portfolio scenario moved from −1.20% to −1.26%, while
indirect Microsoft exposure remained 1.98%. Those directions matched the
pre-run prediction committed before the experiment. To avoid a false claim
about AI-off authorship, I called the underlying scenario function directly
instead of the runner that requires an AI-off attestation.

I also tested the system with missing and invalid Microsoft holdings evidence.
Corporate valuation remained available, but integrated exposure and portfolio
impact became UNKNOWN, no holdings weight was substituted, and the committee
gate blocked implementation. An unknown input should not be disguised as a
known risk estimate.

Two other illustrative stresses stayed in the separate FCFE model. Increasing
capex by 10% in each forecast year reduced FCFE value from $116.94 to $94.71
per share. Reducing operating margin by two percentage points—implemented by
increasing the operating-expense ratio from 21.2% to 23.2%—reduced FCFE value
to $102.73. I did not pass those outputs into the FCFF portfolio integration
because I do not have an economically justified FCFE-to-FCFF bridge. These
are sensitivity assumptions, not forecasts or probabilities.

My final investment action is to **not authorize implementation or a pilot**.
The system recommendation is separately **DEFER / NOT APPROVED**. The
portfolio's 6.58% modeled return comes from classroom assumptions; it does not
show that the actual CPI + 4% net-of-costs objective is met. The calendar-year
loss limit, starting holdings and turnover, five-day liquidity, full issuer
look-through, and valuation staleness also remain unresolved. I would revisit
the recommendation only after those evidence gaps are addressed and a
committee can review current, date-aligned inputs.

I learned that integration requires boundaries around dates, evidence, model
definitions, uncertainty, and authority—not just connected formulas. Next I
would add a defensible FCFF/FCFE reconciliation, current holdings and liquidity
evidence, full issuer look-through, and durable analyst-review records.
