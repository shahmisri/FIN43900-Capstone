"""Adapted Project 1 Microsoft valuation calculations for the capstone."""
from __future__ import annotations

from copy import deepcopy
import math
from statistics import median
from typing import Any


YEARS = [2027, 2028, 2029, 2030, 2031]
START_REVENUE = 331839.0
START_CASH = 20935.0
START_SHORT_TERM_INVESTMENTS = 55908.0
START_INVENTORY = 1397.0
START_PPE = 313076.0
START_TOTAL_ASSETS = 758376.0
START_DEBT = 40294.0
START_TOTAL_LIABILITIES = 315989.0
START_EQUITY = 442387.0
START_OTHER_ASSETS = (
    START_TOTAL_ASSETS
    - START_CASH
    - START_SHORT_TERM_INVESTMENTS
    - START_INVENTORY
    - START_PPE
)
START_OTHER_LIABILITIES = START_TOTAL_LIABILITIES - START_DEBT

REVENUE_GROWTH = [0.12, 0.11, 0.10, 0.09, 0.08]
GROSS_MARGIN = 0.68
OPERATING_EXPENSE_RATIO = 0.212
DEPRECIATION_RATE = 0.123
TAX_RATE = 0.194
INVENTORY_DAYS = 5.0
CAPEX = [120000.0, 125000.0, 130000.0, 135000.0, 140000.0]
OTHER_ASSET_RATE = 0.02
FLOOR_PLAN = 0.0
DEBT = START_DEBT
OTHER_LIABILITIES = START_OTHER_LIABILITIES
SHORT_TERM_INVESTMENTS = START_SHORT_TERM_INVESTMENTS
DISTRIBUTIONS = 0.0
MINIMUM_CASH = 0.0
COST_OF_EQUITY = 0.10
TERMINAL_GROWTH = 0.03
SHARES = 7453.0

STARTING_FCFF = 69_446.2199
YEARLY_GROWTH_RATES = [0.15, 0.13, 0.11, 0.09, 0.07]
WACC = 0.10
FCFF_TERMINAL_GROWTH = 0.03
NON_OPERATING_CASH = 76_843.0
DILUTED_SHARES = 7_453.0

TARGET = {"name": "Microsoft Corporation", "ticker": "MSFT", "price": 501.02, "eps": 17.95}
PEERS = (
    {"name": "Oracle Corporation", "ticker": "ORCL", "price": 141.32, "eps": 5.83},
    {"name": "Adobe Inc.", "ticker": "ADBE", "price": 286.08, "eps": 16.70},
)

# Reported figures are comparison references, not model inputs or substitutes.
REFERENCE_RESULTS = {
    "valuation_date": "2026-09-01",
    "market_price": 501.02,
    "fcff_per_share": 197.71,
    "fcfe_per_share": 116.94,
    "comparable_per_share": 371.30,
    "recommendation": "WATCH / DEFER",
}


def assert_balanced(
    year: int, gap: float, cash: float, minimum_cash: float = MINIMUM_CASH
) -> None:
    """Preserve Project 1 balance-sheet and minimum-cash checks."""
    if abs(gap) > 0.1:
        raise ValueError(f"{year} balance sheet does not balance. Gap = {gap:.1f}")
    if cash < minimum_cash - 0.1:
        raise ValueError(f"{year} cash is below the minimum. Cash = {cash:.1f}")


def base_inputs() -> dict[str, Any]:
    """Return the original Microsoft pro-forma assumptions."""
    return {
        "revenue_growth": deepcopy(REVENUE_GROWTH),
        "gross_margin": GROSS_MARGIN,
        "operating_expense_ratio": OPERATING_EXPENSE_RATIO,
        "depreciation_rate": DEPRECIATION_RATE,
        "tax_rate": TAX_RATE,
        "inventory_days": INVENTORY_DAYS,
        "capex": deepcopy(CAPEX),
        "other_asset_rate": OTHER_ASSET_RATE,
        "floor_plan": FLOOR_PLAN,
        "debt": DEBT,
        "other_liabilities": OTHER_LIABILITIES,
        "short_term_investments": SHORT_TERM_INVESTMENTS,
        "distributions": DISTRIBUTIONS,
        "minimum_cash": MINIMUM_CASH,
        "cost_of_equity": COST_OF_EQUITY,
        "terminal_growth": TERMINAL_GROWTH,
        "shares": SHARES,
    }


def opening_state() -> dict[str, float]:
    """Return the FY2026 opening balances used by the source model."""
    return {
        "revenue": START_REVENUE,
        "cash": START_CASH,
        "short_term_investments": START_SHORT_TERM_INVESTMENTS,
        "inventory": START_INVENTORY,
        "ppe": START_PPE,
        "other_assets": START_OTHER_ASSETS,
        "debt": START_DEBT,
        "other_liabilities": START_OTHER_LIABILITIES,
        "equity": START_EQUITY,
    }


def run_model(inputs: dict[str, Any]) -> dict[str, Any]:
    """Run the original five-year FCFE pro-forma without changing its formulas."""
    required = (
        "revenue_growth",
        "gross_margin",
        "operating_expense_ratio",
        "depreciation_rate",
        "tax_rate",
        "inventory_days",
        "capex",
        "other_asset_rate",
        "debt",
        "other_liabilities",
        "short_term_investments",
        "distributions",
        "minimum_cash",
        "cost_of_equity",
        "terminal_growth",
        "shares",
    )
    missing = [key for key in required if key not in inputs]
    if missing:
        raise ValueError(f"Missing FCFE model inputs: {', '.join(missing)}.")
    if len(inputs["revenue_growth"]) != len(YEARS) or len(inputs["capex"]) != len(YEARS):
        raise ValueError("FCFE revenue growth and capex inputs must cover five years.")
    values = [
        *inputs["revenue_growth"],
        *inputs["capex"],
        *(
            inputs[key]
            for key in required
            if key not in {"revenue_growth", "capex"}
        ),
    ]
    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        for value in values
    ):
        raise ValueError("FCFE model inputs must be finite numeric values.")
    if any(growth <= -1 for growth in inputs["revenue_growth"]):
        raise ValueError("FCFE revenue growth must be greater than -100%.")
    if any(capex < 0 for capex in inputs["capex"]):
        raise ValueError("FCFE capital expenditures cannot be negative.")
    if inputs["shares"] <= 0:
        raise ValueError("FCFE diluted shares must be positive.")
    if inputs["cost_of_equity"] <= inputs["terminal_growth"]:
        raise ValueError("FCFE terminal growth must be below cost of equity.")

    state = opening_state()
    results: list[dict[str, Any]] = []

    for i, year in enumerate(YEARS):
        opening = state.copy()
        revenue = opening["revenue"] * (1 + inputs["revenue_growth"][i])
        gross_profit = revenue * inputs["gross_margin"]
        operating_expenses = revenue * inputs["operating_expense_ratio"]
        depreciation = opening["ppe"] * inputs["depreciation_rate"]
        operating_income = gross_profit - operating_expenses - depreciation
        pretax_income = operating_income
        taxes = max(0, pretax_income) * inputs["tax_rate"]
        net_income = pretax_income - taxes

        cost_of_revenue = revenue - gross_profit
        inventory = cost_of_revenue * inputs["inventory_days"] / 365
        change_inventory = inventory - opening["inventory"]
        ppe = opening["ppe"] + inputs["capex"][i] - depreciation
        change_revenue = revenue - opening["revenue"]
        change_other_assets = inputs["other_asset_rate"] * change_revenue
        other_assets = opening["other_assets"] + change_other_assets
        short_term_investments = opening["short_term_investments"]
        debt = inputs["debt"]
        other_liabilities = inputs["other_liabilities"]
        equity = opening["equity"] + net_income - inputs["distributions"]

        fcfe = (
            net_income
            + depreciation
            - inputs["capex"][i]
            - change_inventory
            - change_other_assets
        )
        cash = opening["cash"] + fcfe - inputs["distributions"]
        total_assets = cash + short_term_investments + inventory + ppe + other_assets
        total_liabilities = debt + other_liabilities
        balance_gap = total_assets - (total_liabilities + equity)
        invalid_reasons = []
        if abs(balance_gap) > 0.1:
            invalid_reasons.append(f"balance gap {balance_gap:.1f}")
        if cash < inputs["minimum_cash"] - 0.1:
            invalid_reasons.append(f"cash {cash:.1f} below minimum")

        results.append(
            {
                "year": year,
                "revenue": revenue,
                "gross_profit": gross_profit,
                "operating_expenses": operating_expenses,
                "depreciation": depreciation,
                "operating_income": operating_income,
                "pretax_income": pretax_income,
                "taxes": taxes,
                "net_income": net_income,
                "cash": cash,
                "short_term_investments": short_term_investments,
                "inventory": inventory,
                "ppe": ppe,
                "other_assets": other_assets,
                "total_assets": total_assets,
                "debt": debt,
                "other_liabilities": other_liabilities,
                "total_liabilities": total_liabilities,
                "equity": equity,
                "fcfe": fcfe,
                "capex": inputs["capex"][i],
                "balance_gap": balance_gap,
                "invalid_reasons": invalid_reasons,
            }
        )

        state = {
            "revenue": revenue,
            "cash": cash,
            "short_term_investments": short_term_investments,
            "inventory": inventory,
            "ppe": ppe,
            "other_assets": other_assets,
            "debt": debt,
            "other_liabilities": other_liabilities,
            "equity": equity,
        }

    pv_fcfe = sum(
        result["fcfe"] / ((1 + inputs["cost_of_equity"]) ** i)
        for i, result in enumerate(results, start=1)
    )
    terminal_fcfe = results[-1]["fcfe"] * (1 + inputs["terminal_growth"])
    terminal_value = terminal_fcfe / (
        inputs["cost_of_equity"] - inputs["terminal_growth"]
    )
    pv_terminal = terminal_value / ((1 + inputs["cost_of_equity"]) ** 5)
    equity_value = pv_fcfe + pv_terminal

    return {
        "inputs": deepcopy(inputs),
        "results": results,
        "pv_fcfe": pv_fcfe,
        "pv_terminal": pv_terminal,
        "equity_value": equity_value,
        "value_per_share": equity_value / inputs["shares"],
        "share_after_forecast": pv_terminal / equity_value,
        "invalid": any(result["invalid_reasons"] for result in results),
    }


def value_per_share(
    wacc: float = WACC,
    terminal_growth: float = FCFF_TERMINAL_GROWTH,
    growth_shift: float = 0.0,
) -> float:
    """Calculate FCFF DCF value per diluted share using the source methodology."""
    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        for value in (wacc, terminal_growth, growth_shift)
    ):
        raise ValueError("FCFF valuation inputs must be finite numeric values.")
    if wacc <= 0:
        raise ValueError("WACC must be positive.")
    if terminal_growth >= wacc:
        raise ValueError("terminal growth must be less than WACC")
    adjusted_growth_rates = [rate + growth_shift for rate in YEARLY_GROWTH_RATES]
    if any(rate <= -1.0 for rate in adjusted_growth_rates):
        raise ValueError("a growth rate is -100% or below")

    fcff = []
    current_fcff = STARTING_FCFF
    for growth_rate in adjusted_growth_rates:
        current_fcff *= 1.0 + growth_rate
        fcff.append(current_fcff)

    pv_explicit = sum(
        cash_flow / (1.0 + wacc) ** year
        for year, cash_flow in enumerate(fcff, start=1)
    )
    terminal_value = fcff[-1] * (1.0 + terminal_growth) / (wacc - terminal_growth)
    pv_terminal = terminal_value / (1.0 + wacc) ** 5
    equity_value = pv_explicit + pv_terminal + NON_OPERATING_CASH - DEBT
    return equity_value / DILUTED_SHARES


def reconciliation_summary(
    fcfe_model: dict[str, Any],
) -> dict[str, Any]:
    """Adapt the top-level FCFF/FCFE reconciliation script into a callable result."""
    fcff_forecast = []
    current_fcff = STARTING_FCFF
    for growth_rate in YEARLY_GROWTH_RATES:
        current_fcff *= 1 + growth_rate
        fcff_forecast.append(current_fcff)

    fcff_pv = sum(
        cash_flow / (1 + WACC) ** year
        for year, cash_flow in enumerate(fcff_forecast, start=1)
    )
    fcff_terminal = (
        fcff_forecast[-1]
        * (1 + FCFF_TERMINAL_GROWTH)
        / (WACC - FCFF_TERMINAL_GROWTH)
    )
    fcff_pv_terminal = fcff_terminal / (1 + WACC) ** 5
    fcff_equity = fcff_pv + fcff_pv_terminal + NON_OPERATING_CASH - DEBT

    return {
        "fcff_forecast": fcff_forecast,
        "fcfe_forecast": [row["fcfe"] for row in fcfe_model["results"]],
        "fcff_pv_explicit": fcff_pv,
        "fcff_pv_terminal": fcff_pv_terminal,
        "fcff_equity_value": fcff_equity,
        "fcff_per_share": fcff_equity / DILUTED_SHARES,
        "fcfe_pv_explicit": fcfe_model["pv_fcfe"],
        "fcfe_pv_terminal": fcfe_model["pv_terminal"],
        "fcfe_equity_value": fcfe_model["equity_value"],
        "fcfe_per_share": fcfe_model["value_per_share"],
        "methodology_note": (
            "FCFF and FCFE are distinct cash-flow definitions and are not a "
            "complete economic reconciliation."
        ),
    }


def comparable_valuation() -> dict[str, Any]:
    """Apply the existing two-peer median P/E method to the recorded inputs."""
    companies = (TARGET, *PEERS)
    for company in companies:
        price = company["price"]
        eps = company["eps"]
        if any(
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
            for value in (price, eps)
        ):
            raise ValueError("Comparable prices and EPS must be positive finite numbers.")
    peer_multiples = [peer["price"] / peer["eps"] for peer in PEERS]
    peer_median = median(peer_multiples)
    return {
        "peer_multiples": peer_multiples,
        "median_pe": peer_median,
        "value_per_share": peer_median * TARGET["eps"],
    }


def run_corporate_valuation() -> dict[str, Any]:
    """Calculate the capstone base case; reported results remain comparisons."""
    fcfe_model = run_model(base_inputs())
    reconciliation = reconciliation_summary(fcfe_model)
    return {
        "valuation_date": REFERENCE_RESULTS["valuation_date"],
        "reference_market_price": TARGET["price"],
        "fcff_per_share": value_per_share(),
        "fcfe_model": fcfe_model,
        "fcfe_per_share": fcfe_model["value_per_share"],
        "comparable": comparable_valuation(),
        "reconciliation": reconciliation,
        "reference_results": REFERENCE_RESULTS.copy(),
        "recommendation": REFERENCE_RESULTS["recommendation"],
    }
