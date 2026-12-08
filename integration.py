"""Evidence-gated corporate valuation and portfolio scenario integration."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import json
import math
from pathlib import Path


VT_HOLDINGS_SOURCE = (
    "https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/"
    "us-products/fact-sheet/F3141.pdf"
)
VT_HOLDINGS_DOCUMENT_CODE = "F3141_092026"
VT_HOLDINGS_PAGE = 2


@dataclass(frozen=True)
class MSFTWeightEvidence:
    """Source metadata for a reported Microsoft weight within VT."""

    weight: float | None = None
    observation_date: date | None = None
    publication_date: date | None = None
    source_available_date: date | None = None
    retrieval_date: date | None = None
    source_url: str | None = None
    document_code: str | None = None
    page: int | None = None
    verified: bool = False


def load_msft_holding_evidence(path: Path) -> MSFTWeightEvidence:
    """Load the retained, sourced holdings record without inferring precision."""
    record = json.loads(path.read_text(encoding="utf-8"))
    weight = record.get("weight_decimal")
    reported_percent = record.get("reported_weight_percent")
    if (
        isinstance(reported_percent, bool)
        or not isinstance(reported_percent, (int, float))
        or not math.isfinite(reported_percent)
        or not 0 <= reported_percent <= 100
    ):
        raise ValueError("reported_weight_percent must be a finite percentage from 0 to 100.")
    if weight is not None and (
        isinstance(weight, bool) or not isinstance(weight, (int, float))
    ):
        raise ValueError("Holdings weight_decimal must be numeric or null.")
    if weight is not None and not math.isclose(
        weight, reported_percent / 100, abs_tol=1e-12
    ):
        raise ValueError("Decimal holding weight does not match the reported percentage.")

    return MSFTWeightEvidence(
        weight=weight,
        observation_date=_parse_date(record.get("holdings_observation_date")),
        publication_date=_parse_date(record.get("publication_date")),
        source_available_date=_parse_date(record.get("source_available_date")),
        retrieval_date=_parse_date(record.get("retrieval_date")),
        source_url=record.get("source_url"),
        document_code=record.get("document_code"),
        page=record.get("page"),
        verified=record.get("verification_status") == "verified",
    )


def _parse_date(value: str | None) -> date | None:
    return date.fromisoformat(value) if value else None


def _valid_evidence_weight(
    evidence: MSFTWeightEvidence, evidence_cutoff: date
) -> float | None:
    if evidence.weight is not None:
        if (
            isinstance(evidence.weight, bool)
            or not isinstance(evidence.weight, (int, float))
            or not math.isfinite(evidence.weight)
            or not 0 <= evidence.weight <= 1
        ):
            raise ValueError("MSFT-in-VT weight must be a finite fraction from 0 to 1.")

    required = (
        evidence.verified
        and evidence.weight is not None
        and evidence.observation_date is not None
        and evidence.source_available_date is not None
        and evidence.retrieval_date is not None
        and evidence.source_url == VT_HOLDINGS_SOURCE
        and evidence.document_code == VT_HOLDINGS_DOCUMENT_CODE
        and evidence.page == VT_HOLDINGS_PAGE
    )
    if not required:
        return None
    dates = (
        evidence.observation_date,
        evidence.source_available_date,
        evidence.retrieval_date,
    )
    if any(source_date > evidence_cutoff for source_date in dates if source_date):
        return None
    if evidence.retrieval_date < evidence.source_available_date:
        return None
    if (
        evidence.publication_date is not None
        and evidence.source_available_date < evidence.publication_date
    ):
        return None
    if evidence.publication_date is not None and evidence.publication_date > evidence_cutoff:
        return None
    return evidence.weight


def _validated_fraction(value: float, name: str) -> float:
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or not 0 <= value <= 1
    ):
        raise ValueError(f"{name} must be a finite fraction from 0 to 1.")
    return value


def effective_msft_exposure(
    vt_weight: float,
    evidence: MSFTWeightEvidence,
    evidence_cutoff: date,
) -> float | None:
    """Return equity exposure through VT, or None when source evidence is unknown."""
    equity_weight = _validated_fraction(vt_weight, "VT weight")
    msft_weight = _valid_evidence_weight(evidence, evidence_cutoff)
    if msft_weight is None:
        return None
    return equity_weight * msft_weight


def _unknown_scenario(
    scenario_type: str,
    reason: str,
    intrinsic_value_per_share: float | None,
    reference_price: float | None,
    reference_price_date: date | None,
) -> dict[str, float | str | None]:
    return {
        "scenario_type": scenario_type,
        "status": f"UNKNOWN — {reason}",
        "intrinsic_value_per_share": intrinsic_value_per_share,
        "reference_price": reference_price,
        "reference_price_date": (
            reference_price_date.isoformat() if reference_price_date else None
        ),
        "scenario_return": None,
        "effective_msft_equity_exposure": None,
        "portfolio_scenario_impact": None,
        "total_msft_issuer_concentration": "UNKNOWN — LQD bond exposure is not included",
        "total_portfolio_risk": "NOT ESTIMATED",
        "integrated_verdict": "UNKNOWN",
    }


def _positive_finite(value: float | None, name: str) -> float:
    if (
        value is None
        or isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value <= 0
    ):
        raise ValueError(f"{name} must be a positive finite number.")
    return value


def valuation_convergence_scenario(
    *,
    vt_weight: float,
    evidence: MSFTWeightEvidence,
    evidence_cutoff: date,
    calculated_intrinsic_value: float | None,
    historical_reference_price: float | None,
    reference_price_date: date | None,
) -> dict[str, float | str | None]:
    """Calculate an isolated hypothetical convergence impact using calculated DCF.

    All portfolio holdings except the VT-linked MSFT equity exposure are held
    unchanged. This is neither a forecast nor a total portfolio-risk estimate.
    """
    _validated_fraction(vt_weight, "VT weight")
    intrinsic = (
        _positive_finite(calculated_intrinsic_value, "Calculated intrinsic value")
        if calculated_intrinsic_value is not None
        else None
    )
    reference_price = (
        _positive_finite(historical_reference_price, "Historical reference price")
        if historical_reference_price is not None
        else None
    )
    if intrinsic is None or reference_price is None:
        return _unknown_scenario(
            "valuation convergence",
            "calculated intrinsic value or historical reference price is missing",
            intrinsic,
            reference_price,
            reference_price_date,
        )
    if reference_price_date is None or reference_price_date > evidence_cutoff:
        return _unknown_scenario(
            "valuation convergence",
            "valid historical reference-price date is unavailable",
            intrinsic,
            reference_price,
            reference_price_date,
        )
    exposure = effective_msft_exposure(vt_weight, evidence, evidence_cutoff)
    if exposure is None:
        return _unknown_scenario(
            "valuation convergence",
            "valid dated VT holdings evidence is unavailable",
            intrinsic,
            reference_price,
            reference_price_date,
        )
    scenario_return = intrinsic / reference_price - 1
    return {
        "scenario_type": "HYPOTHETICAL ISOLATED VALUATION CONVERGENCE",
        "status": "CALCULATED — not a forecast, expected return, or total-risk estimate",
        "intrinsic_value_per_share": intrinsic,
        "reference_price": reference_price,
        "reference_price_date": reference_price_date.isoformat(),
        "scenario_return": scenario_return,
        "effective_msft_equity_exposure": exposure,
        "portfolio_scenario_impact": exposure * scenario_return,
        "all_other_portfolio_assets": "HELD UNCHANGED",
        "total_msft_issuer_concentration": "UNKNOWN — LQD bond exposure is not included",
        "total_portfolio_risk": "NOT ESTIMATED",
        "integrated_verdict": "NOT AN APPROVAL OR MANDATE VERDICT",
    }


def manual_price_shock_scenario(
    *,
    vt_weight: float,
    evidence: MSFTWeightEvidence,
    evidence_cutoff: date,
    hypothetical_price_return: float | None,
) -> dict[str, float | str | None]:
    """Calculate a separate manually specified isolated MSFT price-shock case."""
    _validated_fraction(vt_weight, "VT weight")
    if hypothetical_price_return is not None and (
        isinstance(hypothetical_price_return, bool)
        or not isinstance(hypothetical_price_return, (int, float))
        or not math.isfinite(hypothetical_price_return)
        or hypothetical_price_return < -1
    ):
        raise ValueError("Manual price shock must be finite and at least -100%.")
    if hypothetical_price_return is None:
        result = _unknown_scenario(
            "manual price shock",
            "manual shock is unavailable",
            None,
            None,
            None,
        )
        return result
    exposure = effective_msft_exposure(vt_weight, evidence, evidence_cutoff)
    if exposure is None:
        return _unknown_scenario(
            "manual price shock",
            "valid dated VT holdings evidence is unavailable",
            None,
            None,
            None,
        )
    return {
        "scenario_type": "SEPARATE MANUAL HYPOTHETICAL PRICE SHOCK",
        "status": "CALCULATED — not a forecast, expected return, or total-risk estimate",
        "scenario_return": hypothetical_price_return,
        "effective_msft_equity_exposure": exposure,
        "portfolio_scenario_impact": exposure * hypothetical_price_return,
        "all_other_portfolio_assets": "HELD UNCHANGED",
        "total_msft_issuer_concentration": "UNKNOWN — LQD bond exposure is not included",
        "total_portfolio_risk": "NOT ESTIMATED",
        "integrated_verdict": "NOT AN APPROVAL OR MANDATE VERDICT",
    }


def committee_decision_gate(
    mandate_status: str,
    scenario_status: str,
    ai_decision_use_status: str = "INCOMPLETE",
) -> dict[str, str]:
    """Prevent approval when mandate, scenario, or AI review evidence is incomplete."""
    if mandate_status == "FAIL":
        return {
            "investment_action": "Do not authorize implementation or a pilot",
            "system_approval_status": "BLOCKED — a checkable mandate rule fails",
            "system_verdict": "REJECT",
        }
    if mandate_status != "PASS":
        return {
            "investment_action": "Provisional: do not authorize implementation or a pilot",
            "system_approval_status": "NOT APPROVED — material mandate requirements remain unknown",
            "system_verdict": "DEFER",
        }
    if not scenario_status.startswith("CALCULATED"):
        return {
            "investment_action": "Provisional: do not authorize implementation or a pilot",
            "system_approval_status": "NOT APPROVED — integrated scenario evidence is unavailable",
            "system_verdict": "REVISE",
        }
    if ai_decision_use_status != "ELIGIBLE":
        return {
            "investment_action": "Provisional: do not authorize implementation or a pilot",
            "system_approval_status": "NOT APPROVED — AI risk validation, human review, or scenario coverage is incomplete",
            "system_verdict": "REVISE",
        }
    return {
        "investment_action": "Eligible for committee consideration; no automatic investment action",
        "system_approval_status": "System checks pass; human committee authorization is still required",
        "system_verdict": "APPROVE",
    }
