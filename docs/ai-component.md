# Generative AI Corporate Risk Component

## Status and boundaries

The component is load-bearing for decision-use eligibility: it identifies
source-grounded qualitative risk channels and derives which analyst stress-test
reviews are required. Python owns calculations, source/date checks, controlled
vocabularies, and the mandate gate. A valid response is not a correct
interpretation; I must semantically review each claim. No AI output
can override a failed or unknown portfolio mandate check. A genuine December 7,
2026 Purdue interaction is preserved in
`outputs/live-ai-interaction-2026-12-07.json`; displaying it does not replay a
live interaction. I preserved the aggregate historical review, and
detailed per-finding review entries are unavailable.

The component does not set financial assumptions, probabilities, stock prices,
portfolio weights, or investment recommendations. I own the analysis and
decisions. This is educational work, not investment advice.

## Files and functions

`ai_risk.py` contains:

- `load_risk_evidence()` — loads source excerpts and enforces the proposed
  December 7, 2026 evidence cutoff.
- `build_risk_prompt()` — builds the exact bounded prompt used by the live and
  manual paths.
- `call_genai()` — verifies account-scoped model availability, calls the chat
  completion API, applies bounded retries, and returns sanitized errors.
- `validate_ai_output()` — deterministic schema, source, quote, date, and
  prohibited-content checks.
- `assess_corporate_risks()` — routes live or manually supplied output through
  the same validator and records status.
- `decision_use_eligibility()` — blocks use until validation, human semantic
  review, and all required scenario-coverage reviews are complete.

`data/msft_risk_evidence.json` stores verified excerpts from the Microsoft
FY2026 Form 10-K/Annual Report and FY2026 Q4 earnings release. The evidence
focuses on AI infrastructure cost/margin pressure, infrastructure dependencies,
AI-related capital expenditures, competition, cloud growth, and business
uncertainty. The official Microsoft Investor Relations pages were inspected and
retrieved on December 7, 2026, the same calendar date as the proposed cutoff;
no earlier page-availability date is claimed. Both disclosures are dated July
29, 2026. Excerpts and locators
are recorded verbatim in the JSON file. The SEC filing URL was not used for
quotations because it was not accessible during source verification.

## API configuration

- Chat completions: `https://genai.rcac.purdue.edu/api/chat/completions`
- Account-scoped model list: `https://genai.rcac.purdue.edu/api/models`
- Preferred model: `gpt-oss:120b`
- Configuration: `GENAI_API_KEY` and `GENAI_MODEL` in environment or local
  ignored `.env`.
- Authenticated `/api/models` verification returned HTTP 200 and listed
  `gpt-oss:120b` on December 7, 2026. Availability can change and is rechecked
  before a live completion. The app does not silently substitute a model.
- Requests use bearer authorization, connect/read timeouts, JSON mode for the
  documented vLLM model family, and at most two attempts for transient network,
  rate-limit, or server failures. Secrets and response/request headers are
  never logged or displayed.

Only the user's explicit “Run live AI risk assessment” button initiates a chat
completion. Streamlit reruns do not automatically send completions. A separate
button checks account model availability without requesting an assessment.

## Prompt, output, and validation

The exact prompt is generated from verified evidence and shown in the app. It
asks for JSON with `risk_id`, `risk_category`, `evidence_id`,
`supporting_quote`, `explanation`, `affected_financial_driver`,
`proposed_stress_test`, `uncertainty`, and `requires_human_review`. Controlled
risk categories and drivers are in `ai_risk.py`. Each risk must request human
review and propose qualitative analyst review only.

Validation rejects malformed JSON, extra/missing fields, invalid types,
unsupported categories/drivers, unknown evidence IDs, nonmatching quotations,
unverified or future-dated sources, unauthorized numerical assumptions,
investment directions, and prompt-rule override instructions. Invalid raw
output is retained for audit with a failure disposition; it is not silently
repaired. A matching quotation verifies only textual provenance, not semantic
support.

Accepted driver categories map deterministically to required scenario coverage:
FCFF growth, operating margin, capital expenditure, and discount-rate
sensitivity. Phase 5B executed illustrative FCFF-growth, capex, and margin
sensitivities; capex and margin outputs remain FCFE-only because no justified
FCFE-to-FCFF bridge exists. I completed the historical review of those three
scenarios on December 8, 2026, but acknowledgements are session-only and
must not be carried into new analyses. Decision-use eligibility for a new app
session remains blocked until applicable coverage is reviewed again; mandate
unknowns remain independently blocking.

## Human review

For each finding, the app requests the claim challenged, the source used to
assess it, and an accepted/corrected/rejected disposition. Review is recorded
only when all fields are filled for every finding. I must decide
whether the quote supports the explanation and financial channel; deterministic
validation cannot make that semantic judgment. The application does not
provide an AI-generated final recommendation.

The application also supports manually pasted output. It requires the actual
model ID and interaction date, displays the exact prompt, labels the source as
manually supplied rather than live, and applies the same validator. It does not
create a successful manual interaction automatically. `outputs/ai-interaction-review.json`
is a blank record for a later genuine interaction and review.

Offline tests use explicitly labeled synthetic fixtures only. They are not
actual Purdue model interactions and are not displayed as assessment results.

## Known limitations

- Evidence is a selected FY2026 disclosure set, not a complete risk-factor
  corpus; it does not establish that all material risks are covered.
- Exact quotation matches do not establish interpretation correctness or causal
  materiality.
- The controlled vocabulary and number detector are conservative rules, not a
  semantic proof system. Human review remains mandatory.
- Calculations alone do not mark AI-required stress-test coverage reviewed.
  New app sessions require fresh analyst acknowledgements.
- Portfolio mandate requirements remain unknown or unresolved, including CPI
  plus 4% net-of-cost compliance, the loss limit, liquidity/settlement, starting
  holdings/turnover, and complete issuer look-through.
- The clean-environment and public-GitHub cold-clone verification is documented
  in `docs/clean-environment-verification.md`. Later local edits are not
  represented as having been present in the cloned snapshot.
