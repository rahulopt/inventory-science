"""Solver-independent demand uncertainty extension."""
import math

KEY = ("sku_id", "zone_id", "period_id")

def nonnegative(value):
    return type(value) in (int, float) and value >= 0 and (type(value) is int or math.isfinite(value))

def support_interval(mean, lower_bound, upper_bound, gamma):
    if not all(nonnegative(v) for v in (mean, lower_bound, upper_bound)):
        raise ValueError("Demand values must be finite nonnegative numbers")
    if not lower_bound <= mean <= upper_bound:
        raise ValueError("Expected lower_bound <= mean <= upper_bound")
    if not nonnegative(gamma) or gamma > 1:
        raise ValueError("Gamma must be in [0, 1]")
    if gamma == 0:
        return mean, mean
    if gamma == 1:
        return lower_bound, upper_bound
    return mean - gamma * (mean - lower_bound), mean + gamma * (upper_bound - mean)

def validate_uncertainty(data, *, paired=True):
    """Validate extension against an already validated deterministic instance."""
    expected = {tuple(row[k] for k in KEY): row["quantity"] for row in data["demand"]}
    rows = data.get("demand_uncertainty")
    errors = []
    def add(rule, key, actual, expected_value):
        errors.append(dict(rule=rule, table="demand_uncertainty", key=key, actual=actual, expected=expected_value))
    if not isinstance(rows, list):
        add("DU-001", None, rows, "list")
        return errors
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) and row[k].strip() for k in KEY[:2]) or type(row.get("period_id")) is not int:
            add("DU-001", None, row, "valid composite key")
            continue
        key = tuple(row[k] for k in KEY)
        if key in seen:
            add("DU-002", key, key, "unique key")
        seen.add(key)
        if key not in expected:
            add("DU-003", key, key, "existing demand key")
        values = [row.get(k) for k in ("mean", "lower_bound", "upper_bound")]
        try:
            support_interval(*values, 1)
        except ValueError as exc:
            add("DU-004", key, values, str(exc))
            continue
        if paired and key in expected and values[0] != expected[key]:
            add("DU-005", key, values[0], expected[key])
    for key in expected.keys() - seen:
        add("DU-006", key, None, "explicit uncertainty row")
    return errors
