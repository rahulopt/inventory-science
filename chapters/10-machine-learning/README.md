# Chapter 10 — Machine Learning for Inventory Optimization

[← Curriculum](../../README.md) | [Previous chapter](../09-optimization-under-uncertainty/README.md)

> Alex has years of chocolate-shop data. Can a machine learn which replenishment decision works best, rather than merely predicting tomorrow's demand?

## 10.1 Three different jobs for machine learning

Imagine a weekend festival. A forecasting model predicts 20 boxes of demand. The warehouse has only 15 boxes and two stores compete for them. What should Alex do?

Prediction alone cannot answer this question. We also need costs, constraints, priorities and a decision rule.

| Approach | What is learned | What makes the decision? |
|---|---|---|
| Predict-then-optimize | Demand, lead time, uncertainty or other parameters | A separate optimization model or policy |
| Decision-focused learning | Predictions or model parameters that improve downstream decisions | An optimization layer or policy |
| Direct policy learning | A mapping from observed state to an action | The learned policy, possibly with a feasibility layer |
| Reinforcement learning | Sequential actions through rewards and transitions | A learned policy |

These categories overlap. Reinforcement learning is one possible way to learn a direct policy, not a replacement for all forecasting or optimization.

## 10.2 Predict, then optimize

![Predict then optimize and feedback loop](images/predict-optimize.svg)

*Figure 10.1 — Predictions feed a constrained decision model. Actual operations create new observations, including potentially censored demand.*

Suppose the features available at the decision time are weekday, promotion flag, recent demand and supplier information. An ML model estimates a conditional demand distribution or forecast. An optimizer then chooses orders, allocations and shipments subject to inventory and operational constraints.

The important distinction is between the training objective and the decision objective. A model with a low RMSE may still perform poorly if it systematically underpredicts high-cost demand peaks.

**Think:** If an ML forecast improves by 10% in MAE, must inventory cost improve by 10%?

<details>
<summary>Reveal the answer</summary>

No. Forecast errors have different operational consequences, and constraints can make some changes irrelevant while amplifying others.

</details>

## 10.3 Conditional newsvendor: learning with context

Alex sees that weekday demand and weekend demand have different distributions. Let x describe observable context and D denote uncertain demand. Choose stock q before D is observed.

![Conditional newsvendor objective and quantile](equations/contextual-newsvendor.svg)

The optimal conditional quantile under the single-period assumptions is the underage cost divided by the sum of underage and overage costs. With underage cost ₹8 and overage cost ₹2, the target quantile is 0.8.

The accompanying Python experiment learns a mean or empirical quantile separately for weekday and weekend observations. At every test date, only earlier demand observations are used for training. The current weekday/weekend context is known in advance.

This is a small supervised, cost-aware learning example, not a deep-learning benchmark. It assumes uncensored historical demand, a fresh single-period stock decision, and no carryover or lead time.

## 10.4 Feature engineering and model selection

Potential features include lagged demand, rolling statistics, calendar effects, prices, promotions, stock availability and supplier performance.

| Method | Potential advantage | Limitation |
|---|---|---|
| Linear regression | Interpretable baseline | Limited nonlinear structure |
| Gradient boosting | Nonlinear tabular patterns | Requires careful chronological validation |
| Quantile regression | Direct estimation of conditional quantiles | Calibration may deteriorate under drift |
| Neural sequence models | Flexible temporal relationships | Data and computational requirements |

Train and evaluate on chronological splits. Construct every feature using information available at the forecast origin. Sales observed during stockouts may censor demand; imputing latent demand requires explicit assumptions.

## 10.5 Decision-focused learning

Instead of minimizing prediction error alone, train a predictive model with an objective related to the downstream decision it induces.

Imagine the prediction crosses a threshold that changes a truck allocation. A tiny forecast error can produce a large decision-cost increase. Conversely, a larger error might not alter the chosen allocation at all.

![Decision-focused learning objective and regret](equations/decision-focused.svg)

The realized decision cost compares the predicted-input solution with what actually happens. Decision regret compares that cost with an oracle solution under the same realized parameters and feasible set. Such an oracle is a benchmark, not an implementable decision rule when future information is unavailable.

For optimization layers with discrete decisions, gradients can be difficult or undefined. Surrogate losses, perturbation methods, differentiation through suitable continuous optimization layers and black-box learning are possible approaches. Their validity depends on the formulation. Smart Predict-then-Optimize (SPO and SPO+) is an important example for uncertain linear objective coefficients, under its stated assumptions.

Do not confuse decision-focused learning with using an ordinary ML forecast inside a solver. The latter is conventional predict-then-optimize.

## 10.6 Reinforcement learning: the repeated replenishment game

Alex now operates continuously. An order placed today affects tomorrow's stock, future shortages and later ordering opportunities.

A Markov decision process (MDP) describes sequential decisions using states, actions, rewards and transition dynamics. An inventory state may include on-hand stock, outstanding orders by remaining lead time, backlog, demand regime and available capacity.

- State: what the decision maker currently knows.
- Action: a replenishment or allocation decision.
- Transition: receipts, realized demand and changes to the state.
- Reward: typically negative operating cost, with an explicit service treatment.
- Policy: a mapping from observed state to feasible actions.

![Inventory reinforcement learning and Bellman equations](equations/rl.svg)

The Bellman optimality equation expresses the trade-off between immediate cost and expected future cost. Discounted infinite-horizon results require suitable assumptions; finite-horizon models use time-indexed value functions and a terminal value.

If hidden demand regimes or censored observations make the available state insufficient, the process may be partially observed. Adding every feature does not automatically make it Markov.

**Think:** Why not use reinforcement learning as the default demand forecaster?

<details>
<summary>Reveal the answer</summary>

Forecasting estimates future quantities or distributions. Reinforcement learning selects sequential actions to optimize cumulative rewards. It can use forecasts as state inputs, but a supervised forecasting method is usually the more direct tool for prediction alone.

</details>

## 10.7 Combining ML with MILP

ML and mathematical optimization can complement one another in several ways:

- Predict demand and lead-time distributions for stochastic or rolling-horizon models.
- Generate candidate feasible solutions or warm starts for a MILP solver.
- Predict promising discrete decisions, then repair or validate them through optimization.
- Learn approximations to downstream inventory value functions.
- Rank scenarios or guide search without silently removing required feasibility checks.

A predicted solution is not automatically feasible. If ML fixes variables incorrectly, it may exclude the true optimum or make the reduced problem infeasible. Preserve a fallback and distinguish a heuristic restriction from a solver-proven bound.

A production benchmark should report runtime, feasible-solution rate, objective, bound or gap where available, timeout behavior and performance under distribution shift.

## 10.8 Closed-loop evaluation

Offline forecast accuracy is only one stage of validation. For repeated replenishment, simulate each policy on shared exogenous demand and supply paths. Feed each policy only its own observed sales and stock states, since stockouts change what it can learn.

Compare:

| Measure | Operational interpretation |
|---|---|
| Total cost | Purchasing, ordering, holding and shortage economics |
| Immediate unit fill rate | Fraction of new demand fulfilled immediately |
| Inventory and backlog | Working capital and outstanding service obligations |
| Runtime and fallback rate | Whether decisions meet the operational SLA |
| Tail performance | Protection against unfavorable realizations |

Use separate training, tuning and final evaluation scenarios. A policy trained in a simulator can exploit unrealistic transition or reward assumptions. Stress-test supplier failures, demand shifts and capacity restrictions.

The included experiment is deliberately single-period and therefore does not claim to implement a closed-loop multi-period or reinforcement-learning benchmark.

## 10.9 Run the contextual learning experiment

Both files use Python's standard library.

~~~bash
cd chapters/10-machine-learning
python learning.py
python -m unittest -v
~~~

- [learning.py](learning.py): synthetic contextual demand, empirical mean and quantile policies, chronological evaluation.
- [test_learning.py](test_learning.py): five automated tests of quantiles, cost, context, constant demand and reproducibility.

Try changing the shortage and overage costs in evaluate(). A high shortage cost may favor the quantile policy even when its MAE is worse. An improvement is not guaranteed on a finite test sample.

## 10.10 Exercises

1. What is the difference between a forecast and a replenishment decision?
2. If underage cost is 18 and overage cost is 2, which conditional quantile is optimal in the classical newsvendor?
3. Why should outstanding orders be included in a sequential inventory state?
4. Can a learned MILP warm start certify global optimality by itself?
5. Why should two inventory policies observe their own fulfilled sales during simulation?

<details>
<summary>Reveal answers</summary>

1. The forecast estimates uncertainty; the decision chooses an action given costs, constraints and information.
2. The 90th percentile.
3. Future receipts depend on orders already placed; ignoring them can make the state insufficient.
4. No. A feasible warm start provides an incumbent candidate; certification requires valid bounds and a suitable solver termination status.
5. Different stock availability can censor demand differently, even with the same latent demand path.

</details>

## Further reading

- Elmachtoub and Grigas (2022), *Smart Predict, then Optimize*.
- Sutton and Barto, *Reinforcement Learning: An Introduction*, second edition.
- Powell, *Reinforcement Learning and Stochastic Optimization*.

## Next chapter

Specialized Inventory Systems: perishable stock, spare parts, prepacks and inventory routing.

**Scope:** Introductory theory and a small contextual newsvendor implementation. Differentiable optimization, MILP acceleration, full closed-loop inventory learning and trained RL agents remain future extensions.
