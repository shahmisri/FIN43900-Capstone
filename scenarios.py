"""Financial stress-test functions reusing the preserved Project 1 models."""
from __future__ import annotations

from copy import deepcopy
from datetime import date
import math
import re
from typing import Any, Mapping, Sequence

from corporate import (
    CAPEX,
    OPERATING_EXPENSE_RATIO,
    REFERENCE_RESULTS,
    YEARLY_GROWTH_RATES,
    base_inputs,
    run_model,
    value_per_share,
)
from integration import (
    MSFTWeightEvidence,
    committee_decision_gate,
    valuation_convergence_scenario,
)
from portfolio import PORTFOLIOS


EVIDENCE_CUTOFF = date(2026, 12, 7)
FULL_COMMIT_PATTERN = re.compile(r"^[0-9a-fA-F]{40}$")


def _finite_number(value: Any, label: str) -> float:
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
    ):
        raise ValueError(f"{label} must be a finite number.")
    return float(value)


def _finite_five_year_series(
    values: Sequence[float], label: str
) -> list[float]:
    if isinstance(values, (str, bytes)) or len(values) != 5:
        raise ValueError(f"{label} must contain five annual values.")
    result = [_finite_number(value, label) for value in values]
    return result


def _portfolio_impact(
    intrinsic_value: float,
    *,
    msft_holding_evidence: MSFTWeightEvidence | None,
    vt_weight: float,
) -> dict[str, Any]:
    if msft_holding_evidence is None:
        evidence = MSFTWeightEvidence()
    else:
        evidence = msft_holding_evidence
    return valuation_convergence_scenario(
        vt_weight=vt_weight,
        evidence=evidence,
        evidence_cutoff=EVIDENCE_CUTOFF,
        calculated_intrinsic_value=intrinsic_value,
        historical_reference_price=REFERENCE_RESULTS["market_price"],
        reference_price_date=date.fromisoformat(REFERENCE_RESULTS["valuation_date"]),
    )


def _blocked_system_effect(scenario_status: str) -> dict[str, str]:
    gate = committee_decision_gate(
        mandate_status="UNKNOWN",
        scenario_status=scenario_status,
        ai_decision_use_status="BLOCKED",
    )
    return {
        "system_verdict": gate["system_verdict"],
        "system_approval_status": gate["system_approval_status"],
        "investment_action": gate["investment_action"],
    }


def fcff_growth_stress_test(
    growth_shift: float,
    *,
    msft_holding_evidence: MSFTWeightEvidence | None = None,
    vt_weight: float = PORTFOLIOS["Constrained candidate"][3],
) -> dict[str, Any]:
    """Evaluate a parallel shift to FCFF growth and transmit changed FCFF value.

    The value is calculated with the existing FCFF DCF. Portfolio impact is the
    existing isolated valuation-convergence formula and requires valid dated
    MSFT-in-VT holdings evidence. This function is not run during Phase 5A.
    """
    shift = _finite_number(growth_shift, "FCFF growth shift")
    if any(rate + shift <= -1.0 for rate in YEARLY_GROWTH_RATES):
        raise ValueError("Shifted FCFF annual growth rates must exceed -100%.")
    baseline_value = value_per_share()
    changed_value = value_per_share(growth_shift=shift)
    baseline_integration = _portfolio_impact(
        baseline_value,
        msft_holding_evidence=msft_holding_evidence,
        vt_weight=vt_weight,
    )
    changed_integration = _portfolio_impact(
        changed_value,
        msft_holding_evidence=msft_holding_evidence,
        vt_weight=vt_weight,
    )
    return {
        "scenario": "FCFF growth parallel shift",
        "valuation_method": "Existing FCFF DCF; FCFE remains distinct and unchanged",
        "original_input": 0.0,
        "changed_input": shift,
        "units": "Decimal percentage-point shift applied to each annual FCFF growth rate",
        "original_annual_growth_rates": list(YEARLY_GROWTH_RATES),
        "changed_annual_growth_rates": [rate + shift for rate in YEARLY_GROWTH_RATES],
        "baseline_output_usd_per_share": baseline_value,
        "changed_output_usd_per_share": changed_value,
        "baseline_portfolio_scenario_impact": baseline_integration[
            "portfolio_scenario_impact"
        ],
        "changed_portfolio_scenario_impact": changed_integration[
            "portfolio_scenario_impact"
        ],
        "portfolio_scenario_status": changed_integration["status"],
        "investment_decision_effect": "NOT AUTOMATICALLY EVALUATED — student and committee judgment required",
        "system_approval_effect": _blocked_system_effect(changed_integration["status"]),
    }


def capex_stress_test(changed_capex: Sequence[float]) -> dict[str, Any]:
    """Revalue changed annual capex in the existing FCFE pro-forma only.

    No economically defensible bridge from this standalone FCFE model change to
    the separate FCFF DCF is supplied, so no FCFF or portfolio impact is inferred.
    """
    capex = _finite_five_year_series(changed_capex, "Changed capex")
    if any(value < 0 for value in capex):
        raise ValueError("Capital expenditures cannot be negative.")
    baseline_inputs = base_inputs()
    changed_inputs = deepcopy(baseline_inputs)
    changed_inputs["capex"] = capex
    baseline_model = run_model(baseline_inputs)
    changed_model = run_model(changed_inputs)
    return {
        "scenario": "Capital expenditure",
        "valuation_method": "Existing FCFE pro-forma only",
        "original_input": list(CAPEX),
        "changed_input": capex,
        "units": "USD millions per fiscal year, FY2027-FY2031",
        "baseline_output_usd_per_share": baseline_model["value_per_share"],
        "changed_output_usd_per_share": changed_model["value_per_share"],
        "portfolio_scenario_impact": None,
        "portfolio_impact_status": (
            "NOT ESTIMATED — no validated FCFE-to-FCFF bridge; the integrated "
            "portfolio continues to use the unchanged FCFF valuation"
        ),
        "investment_decision_effect": "NOT AUTOMATICALLY EVALUATED — student and committee judgment required",
        "system_approval_effect": _blocked_system_effect("UNKNOWN — FCFE-only stress"),
    }


def operating_margin_stress_test(
    changed_operating_expense_ratio: float,
) -> dict[str, Any]:
    """Stress operating margin via the source model's operating-expense ratio.

    This changes the FCFE pro-forma's operating-expense-to-revenue ratio while
    gross margin and depreciation assumptions stay fixed. It is not translated
    into FCFF or portfolio risk because no validated bridge is available.
    """
    changed_ratio = _finite_number(
        changed_operating_expense_ratio, "Operating expense ratio"
    )
    if not 0 <= changed_ratio < 1:
        raise ValueError("Operating expense ratio must be in [0, 1).")
    baseline_inputs = base_inputs()
    changed_inputs = deepcopy(baseline_inputs)
    changed_inputs["operating_expense_ratio"] = changed_ratio
    baseline_model = run_model(baseline_inputs)
    changed_model = run_model(changed_inputs)
    return {
        "scenario": "Operating margin via operating-expense ratio",
        "valuation_method": "Existing FCFE pro-forma only",
        "original_input": OPERATING_EXPENSE_RATIO,
        "changed_input": changed_ratio,
        "units": "Operating expenses as a fraction of revenue",
        "baseline_output_usd_per_share": baseline_model["value_per_share"],
        "changed_output_usd_per_share": changed_model["value_per_share"],
        "portfolio_scenario_impact": None,
        "portfolio_impact_status": (
            "NOT ESTIMATED — no validated FCFE-to-FCFF bridge; the integrated "
            "portfolio continues to use the unchanged FCFF valuation"
        ),
        "investment_decision_effect": "NOT AUTOMATICALLY EVALUATED — student and committee judgment required",
        "system_approval_effect": _blocked_system_effect("UNKNOWN — FCFE-only stress"),
    }


def run_locked_changed_input_experiment(
    lock_record: Mapping[str, Any],
    *,
    msft_holding_evidence: MSFTWeightEvidence | None = None,
) -> dict[str, Any]:
    """Run only a complete student-locked input; deliberately not invoked here."""
    required = (
        "student_authored_ai_off_prediction",
        "input_selected",
        "original_input",
        "changed_input",
        "units",
        "expected_direction",
        "expected_decision_effect",
        "pre_run_github_commit_hash",
    )
    missing = [
        key
        for key in required
        if lock_record.get(key) is None or lock_record.get(key) == ""
    ]
    if missing:
        raise ValueError(f"Experiment lock is incomplete: {', '.join(missing)}.")
    if not FULL_COMMIT_PATTERN.fullmatch(
        str(lock_record["pre_run_github_commit_hash"])
    ):
        raise ValueError("Pre-run GitHub commit hash must be a full 40-character SHA.")
    if lock_record.get("prediction_authorship_attestation") is not True:
        raise ValueError("Student-authored AI-off prediction attestation is required.")

    selected = lock_record["input_selected"]
    changed = lock_record["changed_input"]
    if selected == "FCFF growth":
        if lock_record["original_input"] != 0.0:
            raise ValueError("FCFF growth-shift original input must be zero.")
        outcome = fcff_growth_stress_test(
            changed,
            msft_holding_evidence=msft_holding_evidence,
        )
        baseline_output = outcome["baseline_output_usd_per_share"]
        changed_output = outcome["changed_output_usd_per_share"]
        portfolio_impact: Any = outcome["changed_portfolio_scenario_impact"]
        portfolio_status = outcome["portfolio_scenario_status"]
    elif selected == "Capital expenditure":
        if list(lock_record["original_input"]) != list(CAPEX):
            raise ValueError("Original capex values must match the preserved baseline.")
        outcome = capex_stress_test(changed)
        baseline_output = outcome["baseline_output_usd_per_share"]
        changed_output = outcome["changed_output_usd_per_share"]
        portfolio_impact = None
        portfolio_status = outcome["portfolio_impact_status"]
    elif selected == "Operating margin":
        if not math.isclose(
            _finite_number(lock_record["original_input"], "Original input"),
            OPERATING_EXPENSE_RATIO,
            rel_tol=0.0,
            abs_tol=1e-12,
        ):
            raise ValueError("Original operating-expense ratio must match the preserved baseline.")
        outcome = operating_margin_stress_test(changed)
        baseline_output = outcome["baseline_output_usd_per_share"]
        changed_output = outcome["changed_output_usd_per_share"]
        portfolio_impact = None
        portfolio_status = outcome["portfolio_impact_status"]
    else:
        raise ValueError("Input selected must be FCFF growth, Capital expenditure, or Operating margin.")

    if changed_output > baseline_output:
        actual_direction = "UP"
    elif changed_output < baseline_output:
        actual_direction = "DOWN"
    else:
        actual_direction = "UNCHANGED"
    return {
        "student_authored_ai_off_prediction": lock_record[
            "student_authored_ai_off_prediction"
        ],
        "input_selected": selected,
        "original_input": lock_record["original_input"],
        "changed_input": changed,
        "units": lock_record["units"],
        "expected_direction": lock_record["expected_direction"],
        "expected_decision_effect": lock_record["expected_decision_effect"],
        "pre_run_github_commit_hash": lock_record["pre_run_github_commit_hash"],
        "baseline_output": baseline_output,
        "changed_output": changed_output,
        "actual_direction": actual_direction,
        "portfolio_scenario_impact": portfolio_impact,
        "portfolio_scenario_status": portfolio_status,
        "investment_decision_effect": outcome["investment_decision_effect"],
        "system_approval_decision_effect": outcome["system_approval_effect"],
        "failure_diagnosis_if_applicable": "",
        "status": "EXECUTED — callable only after a complete lock record is provided",
    }
