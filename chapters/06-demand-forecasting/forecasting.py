"""Leakage-free rolling-origin comparison using only the standard library."""
from random import Random
from statistics import mean
from math import sqrt

def generate(seed=42, days=140):
    rng = Random(seed)
    return [max(0, round(10 + 0.03*t + (6 if t%7 >= 5 else 0)
                        + rng.gauss(0, 2))) for t in range(days)]

def naive(history, horizon):
    return [history[-1]] * horizon

def seasonal_naive(history, horizon, period=7):
    if len(history) < period:
        raise ValueError("Insufficient history")
    return [history[-period + (h % period)] for h in range(horizon)]

def moving_average(history, horizon, window=7):
    return [mean(history[-window:])] * horizon

def ses(history, horizon, alpha=0.3):
    level = history[0]
    for y in history[1:]:
        level = alpha*y + (1-alpha)*level
    return [level] * horizon

def metrics(actual, predicted):
    if len(actual) != len(predicted) or not actual:
        raise ValueError("Require equal, nonempty vectors")
    errors = [p-a for a,p in zip(actual,predicted)]
    return {"MAE":mean(abs(e) for e in errors),
            "RMSE":sqrt(mean(e*e for e in errors)),
            "bias":mean(errors),
            "WAPE":sum(abs(e) for e in errors)/sum(actual) if sum(actual) else None}

def evaluate(data, model, min_train=28, horizon=7, step=7):
    if min_train < 1 or horizon < 1 or step < 1:
        raise ValueError("Positive window sizes required")
    actual, predicted, totals, total_predictions = [], [], [], []
    for origin in range(min_train, len(data)-horizon+1, step):
        history = data[:origin]
        future = data[origin:origin+horizon]
        forecast = model(history, horizon)
        if len(forecast) != horizon:
            raise ValueError("Wrong forecast horizon")
        actual.extend(future)
        predicted.extend(forecast)
        totals.append(sum(future))
        total_predictions.append(sum(forecast))
    return {"daily":metrics(actual,predicted),
            "lead_time_total":metrics(totals,total_predictions),
            "folds":len(totals)}

if __name__ == "__main__":
    data = generate()
    for model in (naive, seasonal_naive, moving_average, ses):
        print(model.__name__, evaluate(data, model))
