"""Integrated, evidence-gated Streamlit app for the Meridian Foundation capstone."""
from __future__ import annotations

from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

from corporate import (
    REFERENCE_RESULTS,
    base_inputs,
    comparable_valuation,
    reconciliation_summary,
    run_model,
    value_per_share,
)
from ai_risk import (
    assess_corporate_risks,
    api_credentials_configured,
    build_risk_prompt,
    configured_model_id,
    decision_use_eligibility,
    load_risk_evidence,
    verify_genai_model,
)
from integration import (
    committee_decision_gate,
    load_msft_holding_evidence,
    manual_price_shock_scenario,
    valuation_convergence_scenario,
)
from portfolio import (
    MANDATE,
    PORTFOLIOS,
    mandate_checks,
    mandate_status,
    portfolio_metrics,
    portfolio_verdict,
)


ROOT = Path(__file__).resolve().parent
EVIDENCE_CUTOFF = date(2026, 12, 7)
ASSET_ORDER = ("BIL", "IEF", "LQD", "VT")


def _run_live_assessment() -> None:
    st.session_state["ai_assessment"] = assess_corporate_risks(
        mode="live",
        model=configured_model_id(),
    )
    st.session_state.pop("ai_human_review", None)
    st.session_state.pop("ai_review_error", None)


def _run_manual_assessment() -> None:
    raw_output = st.session_state.get("manual_ai_output", "")
    model = st.session_state.get("manual_ai_model", "").strip()
    interaction_date_text = st.session_state.get(
        "manual_ai_interaction_date", ""
    ).strip()
    try:
        interaction_date = date.fromisoformat(interaction_date_text)
    except ValueError:
        interaction_date = None
    metadata_errors = []
    if not model:
        metadata_errors.append("Enter the actual model ID.")
    if interaction_date is None:
        metadata_errors.append("Enter the actual interaction date in YYYY-MM-DD format.")
    elif interaction_date > date.today():
        metadata_errors.append("Interaction date cannot be in the future.")
    if metadata_errors:
        st.session_state["ai_assessment"] = {
            "mode": "manually supplied output",
            "model": model,
            "interaction_date": interaction_date_text,
            "raw_output": raw_output,
            "validation": {
                "valid": False,
                "errors": metadata_errors,
                "risks": [],
                "required_stress_test_coverage": [],
                "disposition": "REJECTED — invalid interaction metadata; raw output retained",
            },
            "analysis_status": "INVALID METADATA",
            "human_review_status": "NOT REVIEWABLE",
            "required_stress_test_coverage": [],
            "decision_use_status": "BLOCKED",
            "error": None,
        }
    else:
        assessment = assess_corporate_risks(
            mode="manual",
            raw_output=raw_output,
            model=model,
        )
        assessment["interaction_date"] = interaction_date.isoformat()
        st.session_state["ai_assessment"] = assessment
    st.session_state.pop("ai_human_review", None)
    st.session_state.pop("ai_review_error", None)


def _check_model_availability() -> None:
    st.session_state["genai_model_check"] = verify_genai_model(
        configured_model_id()
    )


def _record_human_review() -> None:
    assessment = st.session_state.get("ai_assessment")
    if not assessment or assessment.get("analysis_status") != "VALIDATED":
        st.session_state["ai_review_error"] = (
            "A valid assessment is required before recording review."
        )
        return
    review: dict[str, dict[str, str]] = {}
    for risk in assessment["validation"]["risks"]:
        risk_id = risk["risk_id"]
        review[risk_id] = {
            "claim_challenged": st.session_state.get(
                f"review_claim_{risk_id}", ""
            ).strip(),
            "source_used": st.session_state.get(
                f"review_source_{risk_id}", ""
            ).strip(),
            "disposition": st.session_state.get(
                f"review_disposition_{risk_id}", "Select"
            ),
        }
    complete = all(
        row["claim_challenged"]
        and row["source_used"]
        and row["disposition"] in {"accepted", "corrected", "rejected"}
        for row in review.values()
    )
    st.session_state["ai_human_review"] = review
    assessment["human_review_status"] = "COMPLETE" if complete else "PENDING"
    st.session_state["ai_assessment"] = assessment
    st.session_state["ai_review_error"] = (
        "" if complete else "Complete a challenged claim, source, and disposition for every finding."
    )


st.set_page_config(
    page_title="Meridian Foundation | Integrated Financial Analysis",
    layout="wide",
)
st.title("Integrated Corporate Valuation and Portfolio Risk Decision System")
st.caption("FIN 43900 Capstone | Meridian Foundation | Phase 3 AI risk integration")

tabs = st.tabs(
    [
        "Committee Dashboard",
        "Corporate Valuation",
        "Portfolio Analysis",
        "Integrated Scenario Analysis",
        "AI Risk Assessment",
        "Validation and Audit",
    ]
)

fcfe_model = run_model(base_inputs())
corporate = {
    "fcff_per_share": value_per_share(),
    "fcff_model": reconciliation_summary(fcfe_model),
    "fcfe_model": fcfe_model,
    "comparable": comparable_valuation(),
}
corporate["fcfe_per_share"] = corporate["fcfe_model"]["value_per_share"]
weights = PORTFOLIOS["Constrained candidate"]
portfolio = portfolio_metrics(weights)
checks = mandate_checks(weights, expected_return=portfolio["expected_return"])
current_mandate_status = mandate_status(checks)
holding_evidence = load_msft_holding_evidence(ROOT / "data" / "vt_holdings.json")
convergence = valuation_convergence_scenario(
    vt_weight=weights[3],
    evidence=holding_evidence,
    evidence_cutoff=EVIDENCE_CUTOFF,
    calculated_intrinsic_value=corporate["fcff_per_share"],
    historical_reference_price=REFERENCE_RESULTS["market_price"],
    reference_price_date=date.fromisoformat(REFERENCE_RESULTS["valuation_date"]),
)
benchmark_weights = PORTFOLIOS["Benchmark 40% LQD / 60% VT"]
benchmark = portfolio_metrics(benchmark_weights)
ai_evidence = load_risk_evidence()
configured_model = configured_model_id()
ai_assessment = st.session_state.get("ai_assessment")
human_review = st.session_state.get("ai_human_review", {})
human_review_complete = bool(
    ai_assessment
    and ai_assessment.get("analysis_status") == "VALIDATED"
    and len(human_review) == len(ai_assessment["validation"]["risks"])
    and all(
        row.get("claim_challenged")
        and row.get("source_used")
        and row.get("disposition") in {"accepted", "corrected", "rejected"}
        for row in human_review.values()
    )
)
ai_eligibility = decision_use_eligibility(
    ai_assessment,
    human_review_complete=human_review_complete,
    completed_stress_test_coverage=set(),
)
committee = committee_decision_gate(
    current_mandate_status,
    convergence["status"],
    ai_eligibility["status"] if ai_eligibility["eligible"] else "BLOCKED",
)

with tabs[0]:
    st.subheader("Committee Dashboard")
    st.warning(
        "Historical, mixed-date research snapshot. This is not a current market "
        "valuation, a trading backtest, or an approved investment system."
    )
    left, right = st.columns(2)
    with left:
        st.markdown("**Provisional investment action**")
        st.info(committee["investment_action"])
    with right:
        st.markdown("**System verdict**")
        st.code(committee["system_verdict"])
        st.markdown("**System approval status**")
        st.info(committee["system_approval_status"])
    st.write("AI analysis status:", ai_assessment["analysis_status"] if ai_assessment else "NOT RUN")
    st.write("AI decision-use eligibility:", ai_eligibility["status"])
    st.caption(
        "Verdict categories: APPROVE (system checks pass; committee authorization "
        "still required), REVISE, DEFER, or REJECT. Unknown material mandate "
        "requirements always produce DEFER and never authorize implementation."
    )

    st.markdown("#### Calculated corporate baseline")
    st.dataframe(
        pd.DataFrame(
            [
                {"Method": "FCFF DCF", "Calculated": corporate["fcff_per_share"], "Reported reference": REFERENCE_RESULTS["fcff_per_share"]},
                {"Method": "FCFE pro-forma", "Calculated": corporate["fcfe_per_share"], "Reported reference": REFERENCE_RESULTS["fcfe_per_share"]},
                {"Method": "Two-peer median P/E", "Calculated": corporate["comparable"]["value_per_share"], "Reported reference": REFERENCE_RESULTS["comparable_per_share"]},
            ]
        ).style.format({"Calculated": "${:,.2f}", "Reported reference": "${:,.2f}"}),
        hide_index=True,
        use_container_width=True,
    )
    st.markdown("#### Constrained candidate")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Expected return (model)", f"{portfolio['expected_return']:.2%}")
    col2.metric("Volatility (model)", f"{portfolio['volatility']:.2%}")
    col3.metric("Reserve assets", f"{portfolio['reserve_share']:.0%}")
    col4.metric("Mandate status", current_mandate_status)
    st.caption(
        "Previous Project 2 recommendation: do not authorize a pilot. "
        "The current action is provisional; system status is not approved."
    )

with tabs[1]:
    st.subheader("Corporate Valuation")
    st.warning(
        "Historical research snapshot dated September 1, 2026; the $501.02 "
        "Microsoft reference price is not a current December 2026 price."
    )
    col1, col2, col3 = st.columns(3)
    col1.metric("FCFF DCF calculated", f"${corporate['fcff_per_share']:,.2f}")
    col2.metric("FCFE calculated", f"${corporate['fcfe_per_share']:,.2f}")
    col3.metric(
        "Comparable calculated",
        f"${corporate['comparable']['value_per_share']:,.2f}",
    )
    fcff_fcfe_difference = corporate["fcff_per_share"] - corporate["fcfe_per_share"]
    st.write(
        f"FCFF less FCFE: **${fcff_fcfe_difference:,.2f} per share**. "
        "Do not average these distinct model outputs."
    )
    reconciliation = pd.DataFrame(
        {
            "Fiscal year": [2027, 2028, 2029, 2030, 2031],
            "FCFF ($m)": corporate["fcff_model"]["fcff_forecast"],
            "FCFE ($m)": [
                row["fcfe"] for row in corporate["fcfe_model"]["results"]
            ],
        }
    )
    reconciliation["FCFF less FCFE ($m)"] = (
        reconciliation["FCFF ($m)"] - reconciliation["FCFE ($m)"]
    )
    st.dataframe(
        reconciliation.style.format(
            {
                "FCFF ($m)": "${:,.1f}",
                "FCFE ($m)": "${:,.1f}",
                "FCFF less FCFE ($m)": "${:,.1f}",
            }
        ),
        hide_index=True,
        use_container_width=True,
    )
    st.caption(
        "FCFF: starting FCFF $69,446.2199m; growth 15%, 13%, 11%, 9%, 7%; "
        "WACC 10%; terminal growth 3%; cash less debt added; 7,453m shares. "
        "FCFE: revenue growth 12%, 11%, 10%, 9%, 8%; 68% gross margin; 21.2% "
        "operating-expense ratio; depreciation at 12.3% of opening PP&E; tax 19.4%; "
        "capex $120bn–$140bn; cost of equity 10%; terminal growth 3%; 7,453m shares."
    )
    st.info(
        "The forecast cash flows differ materially because these are distinct "
        "FCFF/FCFE approaches with different forecast mechanics. See "
        "docs/phase2-verification.md; the difference is not reconciled."
    )
    st.write(
        "Reference price: $501.02 on 2026-09-01 (historical research input, "
        "not a current price). Comparable result uses the original two-peer "
        "median P/E inputs, whose source date conventions remain unverified."
    )

with tabs[2]:
    st.subheader("Portfolio Analysis")
    allocation = pd.DataFrame(
        {
            "Asset": ASSET_ORDER,
            "Candidate allocation": weights,
            "Benchmark allocation": benchmark_weights,
        }
    )
    st.dataframe(
        allocation.style.format(
            {"Candidate allocation": "{:.0%}", "Benchmark allocation": "{:.0%}"}
        ),
        hide_index=True,
        use_container_width=True,
    )
    compare = pd.DataFrame(
        [
            {
                "Portfolio": "Constrained candidate",
                "Model return": portfolio["expected_return"],
                "Model volatility": portfolio["volatility"],
                "Reserve share": portfolio["reserve_share"],
            },
            {
                "Portfolio": "Benchmark (40% LQD / 60% VT)",
                "Model return": benchmark["expected_return"],
                "Model volatility": benchmark["volatility"],
                "Reserve share": benchmark["reserve_share"],
            },
        ]
    )
    st.dataframe(
        compare.style.format(
            {
                "Model return": "{:.2%}",
                "Model volatility": "{:.2%}",
                "Reserve share": "{:.0%}",
            }
        ),
        hide_index=True,
        use_container_width=True,
    )
    st.write(
        "Mandate reserve: minimum 3% in BIL/IEF. Candidate reserve is "
        f"{portfolio['reserve_share']:.0%}. The actual objective remains "
        f"{MANDATE['objective']}; the Lab 14 return comparison is not proof of it."
    )
    st.write("Overall mandate status:", f"**{current_mandate_status}**")
    display_checks = pd.DataFrame(checks)
    display_checks["Status"] = display_checks["Result"].replace(
        {"NOT TESTABLE": "UNKNOWN", "UNRESOLVED": "UNKNOWN"}
    )
    st.dataframe(display_checks, hide_index=True, use_container_width=True)
    st.caption(
        "Candidate does not satisfy all documented evidence gates. "
        + portfolio_verdict(checks)
    )
    st.write(
        "Turnover limit: 25% annually absent approval; starting holdings are "
        "missing. Liquidity requirement: 90% redeemable within five business days; "
        "fund settlement evidence is missing. Loss limit: unresolved; no threshold "
        "is invented here."
    )

with tabs[3]:
    st.subheader("Integrated Scenario Analysis")
    st.write(
        "VT holdings observation: September 30, 2026; source retrieved and reviewed "
        "December 7, 2026; source's exact publication date is unknown."
    )
    st.write(
        "Effective MSFT equity exposure through VT: "
        f"{convergence['effective_msft_equity_exposure']:.2%} of portfolio."
    )
    st.warning(
        "Hypothetical isolated valuation-convergence scenario. The input is the "
        "calculated FCFF intrinsic value divided by the September 1, 2026 historical "
        "reference price, less one. It is not a forecast, expected return, or "
        "probability-weighted outcome."
    )
    col1, col2 = st.columns(2)
    col1.metric("Hypothetical MSFT valuation-convergence return", f"{convergence['scenario_return']:.2%}")
    col2.metric("Isolated portfolio scenario impact", f"{convergence['portfolio_scenario_impact']:.2%}")
    st.write(
        "All other portfolio assets are held unchanged for this isolated calculation. "
        "Total portfolio risk is not estimated. Total Microsoft issuer concentration "
        "is UNKNOWN because LQD bond exposure and complete issuer look-through are not included."
    )

    with st.expander("Separate manual hypothetical MSFT price shock"):
        enable_shock = st.checkbox("Enter a separate manual price shock", value=False)
        if enable_shock:
            shock_percent = st.number_input(
                "Hypothetical MSFT price shock (%)",
                min_value=-100.0,
                max_value=500.0,
                value=-20.0,
                step=1.0,
                help="Manual isolated scenario only; not a forecast or corporate-valuation output.",
            )
            shock = manual_price_shock_scenario(
                vt_weight=weights[3],
                evidence=holding_evidence,
                evidence_cutoff=EVIDENCE_CUTOFF,
                hypothetical_price_return=shock_percent / 100,
            )
            st.metric(
                "Separate isolated portfolio impact",
                f"{shock['portfolio_scenario_impact']:.2%}",
            )
            st.caption("This separate shock does not use or alter the FCFF valuation.")

    st.write(
        "Provisional committee action:",
        committee["investment_action"],
    )
    st.write("System status:", committee["system_approval_status"])

with tabs[4]:
    st.subheader("AI Risk Assessment")
    st.write(
        "The AI identifies disclosure-based risk channels and required analyst "
        "stress-test coverage. It does not calculate financial outcomes or make "
        "investment decisions. Valid output still requires student semantic review."
    )
    st.write("Evidence cutoff:", EVIDENCE_CUTOFF.isoformat())
    st.warning(
        "Assessments and student review entries in this app session are held in "
        "Streamlit session_state and are not automatically written to disk. "
        "Preserve genuine prompt, response, validation, and review records separately."
    )
    st.write("Configured model:", f"`{configured_model}` (no automatic substitution)")
    model_check = st.session_state.get("genai_model_check")
    if model_check:
        api_status = model_check["status"]
    elif api_credentials_configured():
        api_status = "NOT CHECKED — credentials configured; model availability unknown"
    else:
        api_status = "UNAVAILABLE — GENAI_API_KEY is not configured"
    st.write(
        "API/model availability:",
        api_status,
    )
    st.button(
        "Verify authenticated model availability",
        key="verify_genai_model",
        on_click=_check_model_availability,
    )
    if model_check:
        st.caption(
            "This button queries only the authenticated `/api/models` endpoint. "
            "It does not request a risk assessment."
        )
    st.markdown("#### Verified evidence sources")
    st.dataframe(
        pd.DataFrame(
            [
                {
                    "Evidence ID": row["evidence_id"],
                    "Disclosure": row["source_document"],
                    "Date": row["filing_or_publication_date"],
                    "Availability observed": row["source_availability_observed_date"],
                    "Retrieved": row["retrieval_date"],
                    "Section": row["section_or_page"],
                    "Source URL": row["source_url"],
                    "Verification": row["verification_status"],
                }
                for row in ai_evidence
            ]
        ),
        hide_index=True,
        use_container_width=True,
    )
    exact_prompt = build_risk_prompt(ai_evidence)
    with st.expander("Exact generated prompt"):
        st.code(exact_prompt, language="text")

    st.markdown("#### Live Purdue GenAI assessment")
    st.caption(
        "A completion request is sent only when you press the button below. "
        "No chat-completion request is made on ordinary Streamlit reruns."
    )
    st.button(
        "Run live AI risk assessment",
        key="run_live_ai_assessment",
        on_click=_run_live_assessment,
    )
    st.markdown("#### Manual fallback — same validation, no bypass")
    st.text_input(
        "Actual model ID used",
        value=configured_model,
        key="manual_ai_model",
    )
    st.text_input(
        "Actual interaction date (YYYY-MM-DD)",
        key="manual_ai_interaction_date",
        placeholder="Enter the real date of the external interaction",
    )
    st.text_area(
        "Paste the actual AI output; do not enter a test fixture here",
        key="manual_ai_output",
        height=180,
    )
    st.button(
        "Validate manually supplied output",
        key="validate_manual_ai_output",
        on_click=_run_manual_assessment,
    )
    st.caption(
        "Manual output is labeled separately from live API output and offline "
        "synthetic test fixtures. It uses the same deterministic validator."
    )

    ai_assessment = st.session_state.get("ai_assessment")
    if ai_assessment:
        st.markdown("#### Current assessment and validation")
        st.write(
            "Source:",
            ai_assessment.get("mode", "unknown"),
            "| Model:",
            ai_assessment.get("model", "unknown") or "unknown",
            "| Interaction date:",
            ai_assessment.get("interaction_date", "not recorded") or "not recorded",
        )
        st.write("Analysis status:", ai_assessment.get("analysis_status"))
        if ai_assessment.get("error"):
            st.error(ai_assessment["error"])
        validation = ai_assessment.get("validation")
        if validation:
            st.write("Validation disposition:", validation["disposition"])
            if validation["errors"]:
                st.error("Validation failures: " + "; ".join(validation["errors"]))
            if validation["valid"]:
                st.write(
                    "Validated risk categories:",
                    ", ".join(ai_assessment["validated_risk_categories"]),
                )
                st.dataframe(
                    pd.DataFrame(validation["risks"]),
                    hide_index=True,
                    use_container_width=True,
                )
                st.write(
                    "Required stress-test coverage:",
                    ", ".join(validation["required_stress_test_coverage"]),
                )
                st.write("Human review status:", "COMPLETE" if human_review_complete else "PENDING")
                st.write("Decision-use eligibility:", ai_eligibility["status"])
                with st.expander("Raw AI output retained for audit"):
                    st.code(ai_assessment.get("raw_output") or "", language="json")
                st.markdown("##### Student semantic review record")
                with st.form("ai_human_review_form"):
                    for risk in validation["risks"]:
                        risk_id = risk["risk_id"]
                        st.markdown(f"**{risk_id}: {risk['risk_category']}**")
                        st.write("AI explanation:", risk["explanation"])
                        st.text_area(
                            "Claim challenged by student",
                            key=f"review_claim_{risk_id}",
                        )
                        st.text_input(
                            "Source used to assess the claim",
                            key=f"review_source_{risk_id}",
                        )
                        st.selectbox(
                            "Disposition",
                            ["Select", "accepted", "corrected", "rejected"],
                            key=f"review_disposition_{risk_id}",
                        )
                    st.form_submit_button(
                        "Record semantic review",
                        on_click=_record_human_review,
                    )
                if st.session_state.get("ai_review_error"):
                    st.warning(st.session_state["ai_review_error"])
                st.warning(
                    "Required stress-test coverage is not executed or marked complete "
                    "in Phase 3. Decision-use eligibility therefore remains blocked."
                )
            elif ai_assessment.get("raw_output") is not None:
                with st.expander("Unvalidated raw output retained for audit"):
                    st.code(ai_assessment["raw_output"], language="json")
        else:
            if ai_assessment.get("raw_output") is not None:
                with st.expander("Unvalidated raw output retained for audit"):
                    st.code(ai_assessment["raw_output"], language="json")
            else:
                st.write("No validated findings are available.")
    else:
        st.info("No actual AI assessment has been run or manually supplied.")

with tabs[5]:
    st.subheader("Validation and Audit")
    st.write("Evidence cutoff proposed for committee review: December 7, 2026.")
    st.write(
        "Input dates: corporate valuation/reference price September 1, 2026; ETF "
        "historical observations October 2021–September 2026; VT holding snapshot "
        "September 30, 2026; Vanguard source availability and retrieval observed "
        "December 7, 2026."
    )
    st.write(
        "This is mixed-date research, not a historical backtest. The source's exact "
        "publication date is unknown. DGS10 is quarantined from portfolio decisions."
    )
    st.write(
        "Material unknowns: actual CPI + 4% net-cost compliance; calendar-year loss "
        "limit; starting holdings/turnover; liquidity/settlement; complete issuer "
        "look-through; FCFF/FCFE reconciliation; and staleness of the historical valuation."
    )
    st.write("Formal changed-input experiment: NOT RUN. AI-off prediction: NOT CREATED.")
    st.write("No system or portfolio approval is represented.")
    st.write(
        "See data/source_manifest.csv, data/VT-holdings-data-card.md, and "
        "docs/phase2-verification.md for provenance and test record."
    )
