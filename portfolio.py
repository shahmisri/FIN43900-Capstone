"""Adapted Project 2 Meridian Foundation portfolio calculations."""
from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ASSETS = ("BIL", "IEF", "LQD", "VT")
TRAINING_RETURNS = np.array([0.035, 0.043, 0.050, 0.080], dtype=float)
TRAINING_VOLATILITIES = np.array([0.005, 0.070, 0.060, 0.160], dtype=float)
TRAINING_CORRELATIONS = np.array(
    [
        [1.00, 0.10, 0.05, 0.00],
        [0.10, 1.00, 0.80, -0.10],
        [0.05, 0.80, 1.00, 0.25],
        [0.00, -0.10, 0.25, 1.00],
    ],
    dtype=float,
)

RETURN_PROXY = 0.065
RESERVE_MINIMUM = 0.03
LIQUIDITY_MINIMUM = 0.90
ISSUER_LIMIT = 0.08
TURNOVER_LIMIT = 0.25
RELEASE_TIME = "16:15"

PORTFOLIOS: dict[str, tuple[float, ...]] = {
    "Equal weight": (0.25, 0.25, 0.25, 0.25),
    "Benchmark 40% LQD / 60% VT": (0.00, 0.00, 0.40, 0.60),
    "Constrained candidate": (0.10, 0.10, 0.20, 0.60),
}

MANDATE = {
    "horizon_years": 7,
    "rebalancing": "Annual",
    "objective": "CPI + 4% annually, net of costs, over rolling five-year periods",
    "benchmark": {"BIL": 0.0, "IEF": 0.0, "LQD": 0.40, "VT": 0.60},
    "long_only": True,
    "leverage_allowed": False,
    "reserve_assets": ("BIL", "IEF"),
    "reserve_minimum": 0.03,
    "five_day_redeemable_minimum": 0.90,
    "single_nonexempt_company_limit": 0.08,
    "annual_turnover_limit": 0.25,
    "calendar_year_loss_limit": "UNRESOLVED — CIO clarification required",
    "previous_recommendation": "Do not authorize a pilot",
}


def _validated_weights(weights: Any) -> np.ndarray:
    result = np.asarray(weights, dtype=float)
    if result.shape != (len(ASSETS),) or not np.isfinite(result).all():
        raise ValueError(f"Weights must contain {len(ASSETS)} finite values.")
    if (result < -1e-12).any():
        raise ValueError("Portfolio weights cannot be negative.")
    if not np.isclose(result.sum(), 1.0, atol=1e-9):
        raise ValueError("Portfolio weights must sum to 100%.")
    return result


def _validated_inputs(
    returns: Any,
    volatilities: Any,
    correlations: Any,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    expected = np.asarray(returns, dtype=float)
    risk = np.asarray(volatilities, dtype=float)
    corr = np.asarray(correlations, dtype=float)
    size = len(ASSETS)
    if expected.shape != (size,) or risk.shape != (size,):
        raise ValueError("Return and volatility assumptions must match the ETF universe.")
    if corr.shape != (size, size):
        raise ValueError("Correlation matrix must be square and match the ETF universe.")
    if not np.isfinite(expected).all() or not np.isfinite(risk).all():
        raise ValueError("Return and volatility assumptions must be finite.")
    if (risk < 0).any():
        raise ValueError("Volatilities cannot be negative.")
    if not np.isfinite(corr).all() or (corr < -1).any() or (corr > 1).any():
        raise ValueError("Correlations must be finite and between -1 and 1.")
    if not np.allclose(corr, corr.T, atol=1e-10):
        raise ValueError("Correlation matrix must be symmetric.")
    if not np.allclose(np.diag(corr), 1.0, atol=1e-10):
        raise ValueError("Correlation matrix diagonal values must equal 1.")
    covariance = corr * np.outer(risk, risk)
    if np.linalg.eigvalsh(covariance).min() < -1e-10:
        raise ValueError("Inputs produce a non-positive-semidefinite covariance matrix.")
    return expected, risk, corr


def portfolio_metrics(
    weights: Any,
    returns: Any = TRAINING_RETURNS,
    volatilities: Any = TRAINING_VOLATILITIES,
    correlations: Any = TRAINING_CORRELATIONS,
) -> dict[str, float]:
    """Calculate model return, volatility, and reserve share from stated inputs."""
    w = _validated_weights(weights)
    expected, risk, corr = _validated_inputs(returns, volatilities, correlations)
    covariance = corr * np.outer(risk, risk)
    variance = float(w @ covariance @ w)
    if variance < -1e-10:
        raise ValueError("Portfolio variance is negative.")
    return {
        "expected_return": float(w @ expected),
        "volatility": float(np.sqrt(max(variance, 0.0))),
        "reserve_share": float(w[0] + w[1]),
    }


def evaluate_cpi_plus_four_objective(
    inflation_annual_returns: Any,
    portfolio_annual_returns: Any,
    annual_cost_rate: float | None = None,
) -> dict[str, Any]:
    """Evaluate all aligned rolling five-year CPI + 4% periods.

    Portfolio and inflation values must be annual observations with matching
    calendar-year or otherwise aligned labels. Costs, when supplied, are an
    annual decimal rate applied as ``(1 + portfolio_return) * (1 - cost) - 1``.
    """
    if annual_cost_rate is None:
        return {"Result": "UNKNOWN", "Basis": "Net-cost evidence is unavailable.", "rolling_periods": []}
    if not np.isfinite(annual_cost_rate) or annual_cost_rate < 0:
        return {"Result": "UNKNOWN", "Basis": "Annual cost rate is missing or invalid.", "rolling_periods": []}
    else:
        cost = float(annual_cost_rate)

    inflation = pd.Series(inflation_annual_returns, dtype=float)
    portfolio = pd.Series(portfolio_annual_returns, dtype=float)
    if isinstance(inflation_annual_returns, pd.Series) and isinstance(portfolio_annual_returns, pd.Series):
        common_index = portfolio.index.intersection(inflation.index)
        if len(common_index) == 0:
            return {"Result": "UNKNOWN", "Basis": "Inflation and portfolio return evidence have no aligned period labels.", "rolling_periods": []}
        portfolio = portfolio.loc[common_index].sort_index()
        inflation = inflation.loc[common_index].sort_index()
    if len(inflation) == 0 or len(portfolio) == 0:
        return {"Result": "UNKNOWN", "Basis": "Inflation or portfolio return evidence is missing.", "rolling_periods": []}
    if len(inflation) != len(portfolio):
        return {"Result": "UNKNOWN", "Basis": "Inflation and portfolio return evidence are not aligned by period.", "rolling_periods": []}
    if len(portfolio) < 5:
        return {"Result": "UNKNOWN", "Basis": "At least five aligned annual observations are required.", "rolling_periods": []}
    if not np.isfinite(inflation.to_numpy()).all() or not np.isfinite(portfolio.to_numpy()).all():
        return {"Result": "UNKNOWN", "Basis": "Inflation or portfolio return evidence contains nonfinite values.", "rolling_periods": []}

    periods: list[dict[str, float | str]] = []
    for start in range(len(portfolio) - 4):
        stop = start + 5
        inflation_window = inflation.iloc[start:stop]
        portfolio_window = portfolio.iloc[start:stop]
        inflation_growth = float(np.prod(1.0 + inflation_window.to_numpy()) ** 0.2 - 1.0)
        net_annual_portfolio = ((1.0 + portfolio_window.to_numpy()) * (1.0 - cost) - 1.0)
        portfolio_growth = float(np.prod(1.0 + net_annual_portfolio) ** 0.2 - 1.0)
        target = inflation_growth + 0.04
        periods.append({
            "period": f"{start + 1}-{stop}",
            "net_portfolio_return": portfolio_growth,
            "cpi_plus_4_target": target,
        })

    passed = all(float(period["net_portfolio_return"]) >= float(period["cpi_plus_4_target"]) - 1e-12 for period in periods)
    return {
        "Result": "PASS" if passed else "FAIL",
        "Basis": "PASS only if every available aligned rolling five-year period meets CPI + 4% after supplied annual costs.",
        "rolling_periods": periods,
    }


def evaluate_cpi_plus_four(
    inflation_annual_returns: Any,
    portfolio_annual_returns: Any,
    annual_cost_rate: float | None = None,
) -> dict[str, Any]:
    """Backward-compatible short name for the CPI + 4% objective check."""
    return evaluate_cpi_plus_four_objective(
        inflation_annual_returns, portfolio_annual_returns, annual_cost_rate
    )


def evaluate_calendar_year_loss_limit(
    calendar_year_portfolio_returns: Any,
    calendar_year_loss_threshold: float | None,
) -> dict[str, Any]:
    """Evaluate calendar-year performance against a verified negative threshold.

    A Series indexed by year or month-end dates is supported. Monthly values are
    compounded within each calendar year. A threshold of -0.08 means the year
    fails when its compounded return is below -8%.
    """
    if calendar_year_loss_threshold is None:
        return {"Result": "UNKNOWN", "Basis": "The foundation's verified calendar-year loss threshold is unavailable.", "calendar_years": []}
    if isinstance(calendar_year_loss_threshold, bool) or not np.isfinite(calendar_year_loss_threshold):
        return {"Result": "UNKNOWN", "Basis": "The calendar-year loss threshold is invalid.", "calendar_years": []}
    if isinstance(calendar_year_portfolio_returns, pd.Series):
        returns = calendar_year_portfolio_returns.dropna().astype(float)
        if returns.empty:
            return {"Result": "UNKNOWN", "Basis": "Calendar-year portfolio return evidence is missing.", "calendar_years": []}
        if isinstance(returns.index, pd.DatetimeIndex):
            annual = ((1.0 + returns).groupby(returns.index.year).prod() - 1.0)
        else:
            annual = returns
    else:
        values = pd.Series(calendar_year_portfolio_returns, dtype=float)
        if values.empty:
            return {"Result": "UNKNOWN", "Basis": "Calendar-year portfolio return evidence is missing.", "calendar_years": []}
        if not np.isfinite(values.to_numpy()).all():
            return {"Result": "UNKNOWN", "Basis": "Calendar-year portfolio return evidence is nonfinite.", "calendar_years": []}
        annual = values

    if not np.isfinite(annual.to_numpy()).all():
        return {"Result": "UNKNOWN", "Basis": "Calendar-year portfolio return evidence is nonfinite.", "calendar_years": []}
    threshold = float(calendar_year_loss_threshold)
    if threshold > 0:
        return {"Result": "UNKNOWN", "Basis": "The calendar-year loss threshold must be a non-positive decimal return.", "calendar_years": []}
    periods = [{"year": str(year), "return": float(value)} for year, value in annual.items()]
    breached = any(float(value) < threshold - 1e-12 for value in annual.to_numpy())
    return {
        "Result": "FAIL" if breached else "PASS",
        "Basis": f"Breaches are years with compounded portfolio return below the verified threshold {threshold:.2%}.",
        "calendar_years": periods,
    }


def mandate_checks(
    weights: Any,
    *,
    expected_return: float,
    redeemable_share: float | None = None,
    largest_company_share: float | None = None,
    annual_turnover: float | None = None,
    reserve_minimum: float | None = None,
    cpi_portfolio_annual_returns: Any = None,
    inflation_annual_rates: Any = None,
    annual_cost_rate: float | None = None,
    calendar_year_portfolio_returns: Any = None,
    calendar_year_loss_threshold: float | None = None,
    cpi_returns: Any = None,
    inflation_rates: Any = None,
) -> list[dict[str, str]]:
    """Return evidence-dependent mandate checks while preserving unknown evidence."""
    w = np.asarray(weights, dtype=float)
    if w.shape != (len(ASSETS),) or not np.isfinite(w).all():
        raise ValueError(f"Weights must contain {len(ASSETS)} finite values.")
    if not np.isfinite(expected_return):
        raise ValueError("Expected return must be finite.")
    reserve_share = float(w[0] + w[1])
    reserve_required = RESERVE_MINIMUM if reserve_minimum is None else float(reserve_minimum)
    if reserve_required < 0 or reserve_required > 1 or not np.isfinite(reserve_required):
        raise ValueError("Reserve minimum must be between 0 and 100%.")

    inflation_evidence = (
        inflation_annual_rates if inflation_annual_rates is not None else inflation_rates
    )
    cpi_portfolio_evidence = (
        cpi_portfolio_annual_returns if cpi_portfolio_annual_returns is not None else cpi_returns
    )
    if inflation_evidence is None or cpi_portfolio_evidence is None:
        cpi_check = {
            "Result": "UNKNOWN",
            "Basis": "Aligned five-year CPI, portfolio return, and cost evidence is unavailable.",
        }
    else:
        cpi_check = evaluate_cpi_plus_four_objective(
            inflation_evidence, cpi_portfolio_evidence, annual_cost_rate
        )

    loss_check = evaluate_calendar_year_loss_limit(
        calendar_year_portfolio_returns, calendar_year_loss_threshold
    )
    return [
        {
            "Requirement": "Weights sum to 100%",
            "Result": "PASS" if np.isclose(w.sum(), 1.0, atol=1e-9) else "FAIL",
            "Basis": f"{w.sum():.1%}",
        },
        {
            "Requirement": "Long-only / no leverage in allocation",
            "Result": "PASS" if (w >= -1e-12).all() and w.sum() <= 1.0 + 1e-9 else "FAIL",
            "Basis": "Allocation weights; trading controls not modeled",
        },
        {
            "Requirement": "6.5% classroom return proxy",
            "Result": "PASS" if expected_return >= RETURN_PROXY - 1e-12 else "FAIL",
            "Basis": "Lab 14 assumptions only; not CPI + 4%",
        },
        {
            "Requirement": f"Reserve-eligible assets >= {reserve_required:.0%}",
            "Result": "PASS" if reserve_share >= reserve_required - 1e-12 else "FAIL",
            "Basis": f"{reserve_share:.1%}; BIL and IEF classified from Lab 13",
        },
        {
            "Requirement": "Redeemable within five business days >= 90%",
            "Result": (
                "UNKNOWN"
                if redeemable_share is None
                else "PASS" if redeemable_share >= LIQUIDITY_MINIMUM else "FAIL"
            ),
            "Basis": (
                "Fund-level settlement/liquidity evidence not supplied"
                if redeemable_share is None
                else f"{redeemable_share:.1%} entered for scenario only"
            ),
        },
        {
            "Requirement": "Single nonexempt company exposure <= 8%",
            "Result": (
                "UNKNOWN"
                if largest_company_share is None
                else "PASS" if largest_company_share <= ISSUER_LIMIT else "FAIL"
            ),
            "Basis": (
                "ETF look-through holdings not supplied"
                if largest_company_share is None
                else f"{largest_company_share:.1%} entered for scenario only"
            ),
        },
        {
            "Requirement": "Annual turnover <= 25% without approval",
            "Result": (
                "UNKNOWN"
                if annual_turnover is None
                else "PASS" if annual_turnover <= TURNOVER_LIMIT else "FAIL"
            ),
            "Basis": (
                "Prior holdings and turnover definition not supplied"
                if annual_turnover is None
                else f"{annual_turnover:.1%} scenario input; definition needs confirmation"
            ),
        },
        {
            "Requirement": "Actual CPI + 4% objective, net of costs",
            "Result": cpi_check["Result"],
            "Basis": cpi_check["Basis"],
        },
        {
            "Requirement": "Calendar-year loss limit",
            "Result": loss_check["Result"],
            "Basis": loss_check["Basis"],
        },
    ]


def portfolio_verdict(checks: list[dict[str, str]]) -> str:
    outcomes = {check["Result"] for check in checks}
    if "FAIL" in outcomes:
        return "FAILS at least one checkable mandate rule"
    if outcomes.intersection({"UNKNOWN", "NOT TESTABLE", "UNRESOLVED"}):
        return "NOT CLEARED — material mandate checks remain unverified"
    return "PASSES all supplied mandate checks"


def mandate_status(checks: list[dict[str, str]]) -> str:
    """Collapse detailed checks to PASS, FAIL, or UNKNOWN for the decision gate."""
    outcomes = {check["Result"] for check in checks}
    if "FAIL" in outcomes:
        return "FAIL"
    if outcomes.intersection({"UNKNOWN", "NOT TESTABLE", "UNRESOLVED"}):
        return "UNKNOWN"
    return "PASS"


def historical_metrics(
    prices: pd.DataFrame, window_months: int | None = None
) -> dict[str, Any]:
    """Summarize supplied adjusted prices as historical, not forecast, evidence."""
    missing = set(ASSETS).difference(prices.columns)
    if missing:
        raise ValueError(f"Price data is missing columns: {', '.join(sorted(missing))}")
    cleaned = prices.loc[:, ASSETS].apply(pd.to_numeric, errors="raise").dropna()
    if (cleaned <= 0).any().any():
        raise ValueError("Prices must be positive.")
    monthly_returns = cleaned.pct_change().dropna()
    if window_months is not None:
        if window_months <= 0:
            raise ValueError("Rolling window must be a positive number of months.")
        monthly_returns = monthly_returns.tail(window_months)
    if len(monthly_returns) < 2:
        raise ValueError("At least two monthly return observations are required.")

    return {
        "observations": len(monthly_returns),
        "annual_returns": monthly_returns.mean() * 12,
        "annual_volatility": monthly_returns.std(ddof=1) * np.sqrt(12),
        "correlations": monthly_returns.corr(),
        "monthly_returns": monthly_returns,
    }


def max_drawdown(monthly_returns: pd.Series) -> float:
    """Calculate peak-to-trough drawdown with starting wealth preserved at 1.00."""
    if monthly_returns.empty or not np.isfinite(monthly_returns.to_numpy()).all():
        raise ValueError("A finite, non-empty return series is required.")
    running = 1.0
    wealth_values = [running]
    for period_return in monthly_returns.to_numpy(dtype=float):
        running *= 1.0 + period_return
        wealth_values.append(running)
    wealth = pd.Series(wealth_values, dtype=float)
    return float((wealth / wealth.cummax() - 1.0).min())


def monthly_rebalanced_portfolio_metrics(
    weights: Any, history: dict[str, Any]
) -> dict[str, float]:
    """Historical comparison: fixed weights applied every monthly return."""
    w = _validated_weights(weights)
    returns = history["monthly_returns"].loc[:, ASSETS]
    portfolio_returns = returns @ w
    return {
        "annualized_arithmetic_return": float(portfolio_returns.mean() * 12),
        "annualized_volatility": float(portfolio_returns.std(ddof=1) * np.sqrt(12)),
        "max_drawdown": max_drawdown(portfolio_returns),
    }


def historical_portfolio_metrics(
    weights: Any,
    history: dict[str, Any],
    *,
    rebalance: str = "annual",
    cost_basis_points: float = 0.0,
) -> dict[str, Any]:
    """Calculate gross or illustrative net historical results.

    The annual convention rebalances on the first available month-end observation
    of each calendar year, before that month's portfolio return. Asset weights
    drift between those dates. Transaction cost is measured as ``turnover / 2``
    times cost basis points per dollar traded, and is applied only at rebalance
    dates. Cost basis points are a hypothetical sensitivity input, not a verified
    fund expense.
    """
    if rebalance != "annual":
        if rebalance == "monthly":
            return monthly_rebalanced_portfolio_metrics(weights, history)
        raise ValueError("rebalance must be 'annual' or 'monthly'")
    if cost_basis_points < 0 or not np.isfinite(cost_basis_points):
        raise ValueError("Cost basis points must be finite and non-negative.")

    target = _validated_weights(weights)
    returns = history["monthly_returns"].loc[:, ASSETS].astype(float)
    if returns.empty:
        raise ValueError("At least one monthly return observation is required.")

    current = target.copy()
    gross_wealth = 1.0
    net_wealth = 1.0
    gross_portfolio_returns: list[float] = []
    net_portfolio_returns: list[float] = []
    rebalance_dates: list[pd.Timestamp] = []
    turnover_values: list[float] = []
    last_year: int | None = None

    for period, period_asset_returns in returns.iterrows():
        period_start_net_wealth = net_wealth
        period_year = pd.Timestamp(period).year
        if last_year is None or period_year != last_year:
            if last_year is not None:
                turnover = float(np.abs(target - current).sum() * 0.5)
                turnover_values.append(turnover)
                net_wealth *= 1.0 - turnover * (cost_basis_points / 10_000.0)
            current = target.copy()
            rebalance_dates.append(pd.Timestamp(period))
        last_year = period_year

        period_asset_returns_array = period_asset_returns.to_numpy(dtype=float)
        gross_period_return = float(current @ period_asset_returns_array)
        gross_wealth *= 1.0 + gross_period_return
        gross_portfolio_returns.append(gross_period_return)

        net_wealth *= 1.0 + gross_period_return
        net_period_return = net_wealth / period_start_net_wealth - 1.0
        net_portfolio_returns.append(net_period_return)

        next_asset_wealth = current * (1.0 + period_asset_returns_array)
        total_asset_wealth = float(next_asset_wealth.sum())
        current = next_asset_wealth / total_asset_wealth

    gross_return_series = pd.Series(gross_portfolio_returns, index=returns.index, dtype=float)
    net_return_series = pd.Series(net_portfolio_returns, index=returns.index, dtype=float)
    return {
        "annualized_arithmetic_return": float(gross_return_series.mean() * 12),
        "annualized_volatility": float(gross_return_series.std(ddof=1) * np.sqrt(12)),
        "max_drawdown": max_drawdown(gross_return_series),
        "gross_wealth": gross_wealth,
        "net_annualized_arithmetic_return": float(net_return_series.mean() * 12),
        "net_annualized_volatility": float(net_return_series.std(ddof=1) * np.sqrt(12)),
        "net_max_drawdown": max_drawdown(net_return_series),
        "ending_net_wealth": net_wealth,
        "rebalance_dates": [timestamp.strftime("%Y-%m-%d") for timestamp in rebalance_dates],
        "annual_turnover": (
            float(np.mean(turnover_values)) if turnover_values else 0.0
        ),
        "cost_basis_points": float(cost_basis_points),
        "portfolio_monthly_returns": gross_return_series,
        "net_portfolio_monthly_returns": net_return_series,
    }


def transaction_cost_drag(
    annual_turnover: float, cost_basis_points: float
) -> float:
    if not 0 <= annual_turnover <= 1:
        raise ValueError("Annual turnover must be between 0% and 100%.")
    if cost_basis_points < 0 or not np.isfinite(cost_basis_points):
        raise ValueError("Transaction cost must be finite and non-negative.")
    return annual_turnover * cost_basis_points / 10_000


def observation_published_by(
    observation_date: str | pd.Timestamp,
    decision_date: str | pd.Timestamp,
    decision_time: str,
) -> bool:
    observed_day = pd.Timestamp(observation_date).date()
    decision_day = pd.Timestamp(decision_date).date()
    decision_clock = pd.Timestamp(f"2000-01-01 {decision_time}").time()
    release_clock = pd.Timestamp(f"2000-01-01 {RELEASE_TIME}").time()
    return observed_day < decision_day or (
        observed_day == decision_day and decision_clock >= release_clock
    )


def eligible_dgs10_observation(
    observations: pd.DataFrame,
    decision_date: str | pd.Timestamp,
    decision_time: str,
) -> pd.Series | None:
    """Select a checked vintage row available by the stated decision time."""
    decision_day = pd.Timestamp(decision_date).date()
    required = {"observation_date", "vintage_date", "value", "point_in_time_checked"}
    if required - set(observations.columns):
        raise ValueError("DGS10 observation file is missing required columns.")
    data = observations.copy()
    data["observation_date"] = pd.to_datetime(data["observation_date"]).dt.date
    data["vintage_date"] = pd.to_datetime(data["vintage_date"]).dt.date
    data = data.loc[
        data["point_in_time_checked"].astype(str).str.lower().eq("true")
        & (data["vintage_date"] <= decision_day)
        & (data["observation_date"] <= decision_day)
    ]
    data = data.loc[
        data["observation_date"].map(
            lambda observed_day: observation_published_by(
                pd.Timestamp(observed_day), pd.Timestamp(decision_day), decision_time
            )
        )
    ]
    if data.empty:
        return None
    return data.sort_values("observation_date").iloc[-1]


def load_price_data(path: Path) -> pd.DataFrame:
    prices = pd.read_csv(path, parse_dates=["Date"]).set_index("Date").sort_index()
    if prices.index.has_duplicates:
        raise ValueError("Price data contains duplicate dates.")
    return prices
