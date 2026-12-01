# Chapter 6 — Demand Forecasting for Inventory Science

[← Curriculum](../../README.md) | [Previous chapter](../05-inventory-simulation/README.md)

> Alex can simulate an entire year of inventory decisions. But how can Alex know how many chocolates to prepare for next weekend?

## 6.1 Predicting the future without seeing it

Alex notices that weekday demand is usually around 10 bars, while weekends are busier. Ordering the same quantity every day may leave excess stock on Mondays and shortages on Saturdays.

A **forecast** is an estimate of a future quantity made using information available at the time of prediction. It is not a promise that the future will exactly match the estimate.

Distinguish:

- Forecast origin: when the prediction is made.
- Forecast horizon: how far ahead we predict.
- Granularity: daily, weekly, SKU-level, warehouse-level or another aggregation.
- Point forecast: one estimated value.
- Probabilistic forecast: a distribution or quantiles of possible values.

## 6.2 Discover the patterns

Demand may exhibit a level, trend, seasonality, irregular fluctuations, or structural changes. A promotion can change demand temporarily; a new competitor may change it permanently.

![Actual demand and seasonal naive predictions](images/weekly-seasonality.svg)

*Figure 6.1 — An illustrative weekly seasonal pattern. The seasonal naive prediction repeats demand from seven days earlier.*

**Think:** If last Saturday Alex sold 17 bars, should Friday's sales of 12 be the only input to Saturday's forecast?

<details>
<summary>Reveal the answer</summary>

No. Last Saturday may be more informative if demand follows a weekly seasonal pattern. Always compare this intuition with actual out-of-sample performance.

</details>

## 6.3 Start with simple forecasting models

Let y_t denote demand observed at time t and h denote the forecast horizon.

### Naive forecast

Use the last observed demand for every future period.

~~~math
\hat{y}_{t+h\mid t}=y_t
~~~

### Seasonal naive

For a seasonal period m, repeat the most recently observed complete season.

~~~math
\hat{y}_{t+h\mid t}=y_{t+h-m\lceil h/m\rceil}
~~~

For daily data with weekly seasonality, m = 7.

### Moving average

Average the latest w observations; this basic version gives a flat forecast at every horizon.

~~~math
\hat{y}_{t+h\mid t}=\frac{1}{w}\sum_{j=0}^{w-1}y_{t-j}
~~~

A larger window smooths noise but responds more slowly to changes.

### Simple exponential smoothing (SES)

Give more weight to recent observations, using a smoothing parameter alpha between zero and one.

~~~math
\ell_t=\alpha y_t+(1-\alpha)\ell_{t-1}
~~~

~~~math
\hat{y}_{t+h\mid t}=\ell_t
~~~

If yesterday's smoothed level is 10, today's actual demand is 16 and alpha is 0.3, the updated level is 11.8.

**Think:** What happens when alpha approaches one?

<details>
<summary>Reveal the answer</summary>

The smoothed level approaches the latest observation, making SES behave like the naive forecast.

</details>

## 6.4 Beyond baselines

| Model | Typical use | Important caution |
|---|---|---|
| Holt | Demand with a trend | Trend may not persist indefinitely |
| Holt-Winters | Trend and seasonality | Requires adequate seasonal history; multiplicative variants have positivity restrictions |
| ARIMA | Autocorrelated time series | Check stationarity assumptions after differencing |
| SARIMA | Seasonal autocorrelation | Requires enough history and careful specification |
| Gradient boosting | Nonlinear relationships using lags, promotions and calendar features | Leakage-free feature construction is essential |
| Quantile regression | Demand quantiles for service or asymmetric cost targets | Check calibration and quantile crossing |

Complex models are candidates, not guaranteed improvements. The accompanying code implements only the four simple baselines.

## 6.5 Intermittent demand: when most days are zero

Alex also stocks a rare gift box. Daily demand might look like [0, 0, 3, 0, 0, 0, 2, 0].

A standard moving average may miss the structure. Croston's method separately smooths nonzero demand sizes and intervals between nonzero demands, updating at positive demand events.

~~~math
\hat{y}=\frac{\hat{z}}{\hat{p}}
~~~

Here z is estimated positive demand size and p is estimated inter-demand interval. The classic estimate has bias; the SBA variant applies the factor (1-alpha/2) under its conventional assumptions. TSB instead smooths demand occurrence probability every period and positive size when a demand event occurs.

Another approach is a hurdle model:

~~~math
\mathbb{E}[D]=P(D>0)\mathbb{E}[D\mid D>0]
~~~

These methods estimate demand differently; their point predictions are not automatically probability distributions or reorder points.

## 6.6 The hidden demand problem

Alex stocks five bars. Eight customers want one, but only five sales appear in the database.

~~~math
S_t=\min(D_t,A_t)
~~~

Here S is observed sales, D is latent demand, and A is available stock in a simple lost-sales system.

A model trained on sales can learn an artificially low demand level. Replenishment based on that prediction may cause further stockouts and more censored observations.

Record stock availability, receipts, stockout periods and unfulfilled demand when possible. Options include censored likelihood models, explicit demand recovery assumptions and sensitivity analysis. Excluding stockout observations can itself introduce selection bias. Demand beyond available stock is not generally identifiable from sales alone.

**Think:** If a shop sells zero bars, does it necessarily mean zero demand?

<details>
<summary>Reveal the answer</summary>

No. The shop may have had no inventory available.

</details>

## 6.7 Data leakage: do not learn from tomorrow

Suppose Alex forecasts next Monday's demand on Sunday evening. A feature created using next Monday's closing stock is not available on Sunday.

The key rule is **point-in-time correctness**:

~~~math
\mathrm{feature\_available\_at}\leq\mathrm{forecast\_origin}
~~~

Event time is not always availability time. A transaction occurring Monday but arriving in the database Wednesday cannot be used in a Tuesday forecast.

Use lagged features, trailing windows that exclude unavailable target observations, and promotion schedules known at the forecast origin. Fit scaling, imputation and model parameters using training data only. Future realized sales or inventory must not enter the features. Historical forecasts should reconstruct what was actually known at each origin.

## 6.8 Backtesting: recreate historical decisions

Randomly splitting time-series rows can allow future information into training. Instead use chronological rolling-origin evaluation.

![Expanding-window rolling-origin evaluation](images/rolling-origin.svg)

*Figure 6.2 — Each fold trains on the past and forecasts the next three periods. Earlier test observations can become training observations at later origins once available.*

Use the same origins and horizons for all models. Tune hyperparameters on validation folds; reserve a final chronological test period for evaluation after model selection. If forecast windows overlap, errors are dependent and should not be treated as independent observations for uncertainty estimates.

## 6.9 Forecast accuracy

Define error as forecast minus actual; positive bias indicates overforecasting.

~~~math
e_t=\hat{y}_t-y_t
~~~

~~~math
\mathrm{MAE}=\frac{1}{n}\sum_{t=1}^{n}|e_t|
~~~

~~~math
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_{t=1}^{n}e_t^2}
~~~

~~~math
\mathrm{Bias}=\frac{1}{n}\sum_{t=1}^{n}e_t
~~~

~~~math
\mathrm{WAPE}=\frac{\sum_t|e_t|}{\sum_t y_t}
~~~

WAPE assumes nonnegative actual demand and is undefined when total actual demand is zero. MAPE divides by individual actual observations and is problematic with zero or small demand. MASE scales errors using a training-set naive benchmark; its denominator must be nonzero. RMSE penalizes large errors more heavily than MAE.

### Why MAE alone is not enough

Assume actual demand is 10 bars every day. Two models predict 8 and 12, respectively. Both have MAE of 2, but one consistently underpredicts and the other overpredicts. If underage costs ₹8 and overage costs ₹2 per unit, the illustrative single-period decision costs are ₹16 and ₹4 respectively.

The same statistical error can have different operational consequences.

## 6.10 Forecast the protection interval

If Alex orders after today's sales and replenishment takes L days, the simulator's daily-review convention requires protection over the next L demand periods. Other review and receipt conventions can require a different interval.

For H future periods, the expected total demand is the sum of their expected values.

~~~math
\hat{D}_{t,H}=\sum_{h=1}^{H}\hat{y}_{t+h\mid t}
~~~

Forecast errors can be correlated across horizons. The variance of the cumulative error includes covariance terms, not just individual variances.

~~~math
\mathrm{Var}\left(\sum_{h=1}^{H}e_h\right)=\sum_{h=1}^{H}\mathrm{Var}(e_h)+2\sum_{i<j}\mathrm{Cov}(e_i,e_j)
~~~

Evaluate forecasts for cumulative lead-time or protection-period demand as well as individual daily predictions.

## 6.11 Probabilistic forecasts and inventory decisions

A point forecast cannot describe the entire uncertainty distribution. A quantile forecast estimates the demand level associated with a given cumulative probability.

For quantile level tau, define u as actual minus predicted quantile. Pinball loss is

~~~math
L_{\tau}(u)=\max(\tau u,(\tau-1)u)
~~~

The newsvendor model from Chapter 4 connects the cost ratio to a demand quantile:

~~~math
\tau=\frac{C_u}{C_u+C_o}
~~~

For a one-period newsvendor with the stated assumptions, the corresponding conditional demand quantile is an optimal stock quantity. For multi-period systems, operational constraints and inventory states also matter.

Do not sum marginal daily quantiles to obtain a cumulative demand quantile in general. Use a joint predictive distribution, suitable scenarios, or direct cumulative-demand forecasting.

Check empirical coverage, calibration and sharpness on held-out data.

## 6.12 Run the Python experiment

The accompanying implementation uses Python's standard library. It generates synthetic daily demand with trend, weekly seasonality and noise, then evaluates naive, seasonal naive, moving average and SES forecasts.

~~~bash
cd chapters/06-demand-forecasting
python forecasting.py
python -m unittest -v
~~~

- [forecasting.py](forecasting.py): synthetic demand, forecasting baselines, metrics and rolling-origin evaluation.
- [test_forecasting.py](test_forecasting.py): tests for seasonal indexing, metric definitions, chronological training windows and reproducibility.

The example uses seven-day nonoverlapping test horizons and expanding training histories. It reports daily metrics and seven-day cumulative-demand metrics. Hyperparameters are fixed in advance; this is a teaching benchmark, not a production model-selection pipeline.

Try changing the weekend demand uplift, noise level and forecast horizon. Which method wins on daily MAE? Does the same method win on cumulative-demand MAE?

## 6.13 Predict, then optimize

A production-oriented inventory workflow is:

~~~mermaid
flowchart TD
    A[Historical sales and availability] --> B[Demand estimation and forecasting]
    B --> C[Demand scenarios or quantiles]
    C --> D[Inventory policy or optimization model]
    D --> E[Replenishment decisions]
    E --> F[Actual cost and customer service]
    F --> G[Monitor and recalibrate]
    G --> A
~~~

Compare forecasting models in a closed-loop inventory simulator on identical demand and supply scenarios. Report fill rate, stockouts, average inventory, total cost and terminal states. Do not assume better forecast MAE automatically produces better inventory decisions.

## 6.14 Exercises

1. Demand over the last three days is 8, 10, 12. Find a three-day moving-average forecast.
2. Yesterday's smoothed level is 10, actual demand today is 16 and alpha is 0.5. Find the updated SES level.
3. Actual demand is [10,20] and predictions are [8,24]. Calculate MAE and bias.
4. Why is a random train-test split risky?
5. Why is observed sales not always actual demand?
6. Why might the best daily forecast not be the best inventory forecast?

<details>
<summary>Reveal answers</summary>

1. 10 units.
2. 13 units.
3. MAE = 3, bias = +1.
4. Future information may leak into earlier predictions.
5. Stockouts can censor demand.
6. Lead-time aggregation, asymmetric shortage and holding costs, forecast uncertainty and operational constraints change the decision objective.

</details>

## Further reading

- Hyndman and Athanasopoulos, [Forecasting: Principles and Practice](https://otexts.com/fpp3/), third edition.
- Croston (1972), *Forecasting and Stock Control for Intermittent Demands*.
- Zipkin, *Foundations of Inventory Management*.

## Next chapter

Mathematical Optimization: turn demand forecasts into feasible replenishment decisions using LP, MILP, lot-sizing and dynamic programming.

**Scope:** Introductory chapter with scientific SVG diagrams, baseline code and a test suite. Advanced models, probabilistic implementations and closed-loop benchmarking remain extensions.
