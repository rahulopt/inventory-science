"""Solver-independent baseline input validation."""
import json
import math
from itertools import product
from pathlib import Path

KEYS = {
    "sku": ("sku_id",), "pack": ("pack_id",), "fdc": ("fdc_id",),
    "zone": ("zone_id",), "period": ("period_id",),
    "configuration": ("singleton",),
    "pack_composition": ("pack_id", "sku_id"),
    "demand": ("sku_id", "zone_id", "period_id"),
    "moq": ("sku_id", "period_id"),
    "initial_pack_stock": ("pack_id",),
    "initial_rdc_stock": ("sku_id",),
    "initial_fdc_stock": ("sku_id", "fdc_id"),
    "pipeline_arrivals": ("pack_id", "period_id"),
    "pack_cost": ("pack_id", "period_id"),
    "pack_transfer_cost": ("pack_id", "fdc_id", "period_id"),
    "loose_transfer_cost": ("sku_id", "fdc_id", "period_id"),
    "fdc_fulfillment_cost": ("sku_id", "fdc_id", "zone_id", "period_id"),
    "direct_fulfillment_cost": ("sku_id", "zone_id", "period_id"),
    "rdc_holding_cost": ("sku_id", "period_id"),
    "fdc_holding_cost": ("sku_id", "fdc_id", "period_id"),
}
FIELDS = {
    "sku": {"name": "str"}, "zone": {"name": "str"},
    "pack": {"lead_time": "positive_int"},
    "fdc": {"capacity": "real"},
    "configuration": {"rdc_capacity": "real", "currency": "str", "period_duration": "str", "moq_mode": "mode"},
    "pack_composition": {"units_per_pack": "positive_int"},
    "demand": {"quantity": "real"}, "moq": {"minimum": "real"},
    "initial_pack_stock": {"quantity": "int"},
    "initial_rdc_stock": {"quantity": "real"},
    "initial_fdc_stock": {"quantity": "real"},
    "pipeline_arrivals": {"quantity": "int"},
    "pack_cost": {"procurement": "real", "unpacking": "real", "holding": "real"},
    "direct_fulfillment_cost": {"rdc_cost": "real", "drop_ship_cost": "real"},
}
for table in ("pack_transfer_cost", "loose_transfer_cost", "fdc_fulfillment_cost", "rdc_holding_cost", "fdc_holding_cost"):
    FIELDS[table] = {"cost": "real"}
MASTER = {"sku_id": "sku", "pack_id": "pack", "fdc_id": "fdc", "zone_id": "zone", "period_id": "period"}

def valid(value, kind):
    if kind == "str":
        return isinstance(value, str) and bool(value.strip())
    if kind == "mode":
        return value in ("published", "sku_units")
    if kind in ("int", "positive_int"):
        return type(value) is int and value >= (1 if kind == "positive_int" else 0)
    return type(value) in (int, float) and math.isfinite(value) and value >= 0

def validate(data):
    errors = []
    def add(rule, table, key, actual, expected):
        errors.append(dict(rule=rule, table=table, key=key, actual=actual, expected=expected))
    if not isinstance(data, dict):
        add("DV-001", None, None, data, "object")
        return errors
    index = {}
    for table, keys in KEYS.items():
        rows = data.get(table)
        index[table] = {}
        if not isinstance(rows, list):
            add("DV-001", table, None, rows, "list")
            continue
        for row in rows:
            if not isinstance(row, dict):
                add("DV-001", table, None, row, "object")
                continue
            schema = {k: "positive_int" if k == "period_id" else "str" for k in keys}
            schema.update(FIELDS.get(table, {}))
            bad = False
            for field, kind in schema.items():
                if not valid(row.get(field), kind):
                    add("DV-001", table, field, row.get(field), kind)
                    bad = True
            if bad:
                continue
            key = tuple(row[k] for k in keys)
            if key in index[table]:
                add("DV-002", table, key, key, "unique key")
            index[table][key] = row
    if errors:
        return errors
    for table, keys in KEYS.items():
        for key in index[table]:
            for field, value in zip(keys, key):
                if field in MASTER and (value,) not in index[MASTER[field]]:
                    add("DV-002", table, key, value, "existing master key")
    for table in MASTER.values():
        if not index[table]:
            add("DV-001", table, None, 0, "nonempty master")
    if len(index["configuration"]) != 1:
        add("DV-001", "configuration", None, len(index["configuration"]), "one row")
    if errors:
        return errors
    cfg = next(iter(index["configuration"].values()))
    periods = sorted(k[0] for k in index["period"])
    if periods != list(range(1, len(periods)+1)):
        add("DV-005", "period", None, periods, "contiguous from 1")
    for table, keys in KEYS.items():
        if table in MASTER.values() or table in ("configuration", "pack_composition", "pipeline_arrivals"):
            continue
        for key in product(*(tuple(k[0] for k in index[MASTER[f]]) for f in keys)):
            if key not in index[table]:
                add("DV-006", table, key, None, "explicit row")
    composition = index["pack_composition"]
    for (p,) in index["pack"]:
        if not any(a == p for a,b in composition):
            add("DV-004", "pack", p, 0, "positive composition")
    for (i,t), row in index["moq"].items():
        if cfg["moq_mode"] == "published" and type(row["minimum"]) is not int:
            add("DV-003", "moq", (i,t), row["minimum"], "integer packs")
        if row["minimum"] > 0 and not any(b == i for a,b in composition):
            add("DV-008", "moq", (i,t), row["minimum"], "eligible pack")
    for (p,t), row in index["pipeline_arrivals"].items():
        if t >= 1 + index["pack"][(p,)]["lead_time"]:
            add("DV-007", "pipeline_arrivals", (p,t), t, "pre-horizon order receipt")
    rdc = sum(r["quantity"] for r in index["initial_rdc_stock"].values())
    for (p,i), row in composition.items():
        rdc += row["units_per_pack"] * (index["initial_pack_stock"].get((p,), {}).get("quantity",0) + index["pipeline_arrivals"].get((p,1), {}).get("quantity",0))
    if rdc > cfg["rdc_capacity"]:
        add("DV-009", "configuration", None, rdc, cfg["rdc_capacity"])
    for (j,), row in index["fdc"].items():
        stock = sum(r["quantity"] for (i,f),r in index["initial_fdc_stock"].items() if f == j)
        if stock > row["capacity"]:
            add("DV-009", "fdc", j, stock, row["capacity"])
    return errors

def load_instance(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    errors = validate(data)
    if errors:
        raise ValueError(json.dumps(errors, default=str))
    return data
