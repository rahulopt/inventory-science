# Chapter 3 — Probability and Statistics for Inventory Science

[← Curriculum](../../README.md) | [Previous chapter](../02-classical-inventory-models/README.md)

> Alex has learned how much chocolate to order when demand is predictable. But what if tomorrow's customers surprise us?

## 3.1 From certainty to uncertainty

Yesterday, Alex sold 10 bars. Does that mean tomorrow's demand will also be 10? Perhaps six customers will arrive. Perhaps fourteen.

The actual number is unknown before tomorrow arrives. We call this a **random variable**. Denote daily demand by $D$.

Probability is a way of describing uncertainty numerically. A probability of zero means an impossible event in our model; one means a certain event.

Suppose Alex uses the following illustrative demand model:

| Demand (bars) | 6 | 8 | 10 | 12 | 14 |
|---|---:|---:|---:|---:|---:|
| Probability | 0.1 | 0.2 | 0.4 | 0.2 | 0.1 |

![Demand probability mass function](images/demand-pmf.svg)

*Figure 3.1 — A discrete demand distribution. The probabilities sum to one.*

**Think:** If Alex stocks 10 bars, what is the probability that demand exceeds stock?

<details>
<summary>Reveal the answer</summary>

P(D > 10) = 0.2 + 0.1 = **0.3**. There is a 30% stockout probability under this one-day model.

</details>

## 3.2 PMF, PDF and CDF

A **probability mass function (PMF)** gives probabilities of individual outcomes for a discrete random variable. A **probability density function (PDF)** describes continuous uncertainty; probabilities are areas under the density, not density heights.

The cumulative distribution function (CDF) works for either type:

```math
F_D(x)=P(D\le x).
```

For the chocolate example, F(8) = 0.3 and F(10) = 0.7. A stock quantity of 10 therefore covers all demand with probability 0.7.

For a continuous demand approximation with density f:

```math
F_D(x)=\int_{-\infty}^{x}f_D(u)\,du.
```

A quantile is the smallest value at which the CDF reaches a specified probability. The 90th percentile of our discrete example is 12 bars.

## 3.3 Expected demand and variability

What is the long-run average daily demand? Multiply each possible outcome by its probability and add:

```math
\mathbb{E}[D]=\sum_d dP(D=d)=10.
```

Expected demand need not equal actual demand on any particular day.

Variance measures squared deviations from the mean:

```math
\operatorname{Var}(D)=\mathbb{E}[(D-\mathbb{E}[D])^2]=4.8.
```

The standard deviation is sqrt(4.8), approximately 2.19 bars.

**Think:** Two shops have the same average demand of 10 bars. One always sells 10, while the other may need anywhere from 0 to 20. Should they keep the same safety stock?

<details>
<summary>Reveal the insight</summary>

Not necessarily. The second shop has more uncertainty. For comparable service targets and other conditions, greater demand variability can require more protection. The mean alone is insufficient.

</details>

## 3.4 Conditional probability and Bayes' theorem

Suppose 20% of days are rainy. On rainy days, the probability of high demand is 0.1; on dry days it is 0.4. These numbers are hypothetical.

By the law of total probability,

```math
P(H)=P(H\mid R)P(R)+P(H\mid R^c)P(R^c)=0.34.
```

If Alex observes high demand, what is the probability that the day was rainy?

```math
P(R\mid H)=\frac{P(H\mid R)P(R)}{P(H)}=\frac{0.02}{0.34}\approx0.0588.
```

Bayes' theorem updates probabilities when new information is observed. Weather, promotions and holidays may help explain demand, but association alone does not establish causation.

## 3.5 Which probability distribution should we use?

| Distribution | Typical inventory application | Important caution |
|---|---|---|
| Bernoulli | Whether an item is requested | One binary outcome |
| Binomial | Number of buyers among a fixed number of independent visitors | Common success probability assumed |
| Poisson | Count demand or arrivals over a period | Mean equals variance; independent Poisson increments in a Poisson process |
| Negative binomial | Overdispersed count demand | Parameter conventions vary |
| Normal | Approximation for aggregated demand or forecast errors | Allows negative values |
| Lognormal | Positive right-skewed quantities or lead times | Strictly positive; cannot represent zero demand |
| Exponential | Time between Poisson arrivals | Constant hazard assumption |

### Poisson example: a spare part

Suppose daily demand has a Poisson distribution with rate 2:

```math
P(D=k)=e^{-2}\frac{2^k}{k!},\qquad k=0,1,\ldots
```

The probability of no requests is e^(-2), approximately 0.1353. Both mean and variance are 2.

If the observed variance greatly exceeds the mean, a negative binomial model or a richer model may be worth considering. Intermittent demand can require separate models for demand occurrence and positive demand size.

## 3.6 Joint demand, covariance and risk pooling

Now Alex operates two shops. Let X and Y be their daily demands.

```math
\mathbb{E}[X+Y]=\mathbb{E}[X]+\mathbb{E}[Y]
```

```math
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y).
```

Suppose both have standard deviation 4. If independent, combined standard deviation is sqrt(32), approximately 5.66. If perfectly positively correlated, it is 8.

This is the intuition behind **risk pooling**: aggregating less-than-perfectly-correlated demand may reduce required safety stock compared with separate buffers under comparable service assumptions. Transport delays, allocation rules and service requirements can change the operational benefit.

Independence implies zero covariance when the relevant moments exist; zero covariance alone does not generally imply independence.

## 3.7 Lead-time demand

Alex must wait three days for replenishment. Suppose daily demands are independent and identically distributed with mean 10 and standard deviation 4.

```math
D_L=\sum_{t=1}^{L}D_t
```

For fixed lead time L:

```math
\begin{aligned}
\mathbb{E}[D_L]=L\mu,\qquad
\operatorname{Var}(D_L)=L\sigma^2.
\end{aligned}
```

Thus, for three days, mean demand is 30 and standard deviation is sqrt(48), approximately 6.93.

Under a normal approximation, a 95% lead-time coverage target gives

```math
ROP=\mu L+1.645\sigma\sqrt{L}\approx41.4.
```

![Normal approximation and safety stock](images/lead-time-demand.svg)

*Figure 3.2 — The safety buffer separates mean lead-time demand from the chosen quantile. The upper tail represents approximately 5% probability of demand exceeding that continuous threshold.*

Round up to 42 if inventory is counted in whole bars. This is a coverage probability, not a general unit fill-rate formula. For only three days the normal approximation may be poor; compare with an exact convolution or simulated distribution where appropriate.

If lead time L is random, independent of an iid daily demand sequence, then

```math
\begin{aligned}
\mathbb{E}[D_L]=\mu\mathbb{E}[L],\qquad
\operatorname{Var}(D_L)=\sigma^2\mathbb{E}[L]+\mu^2\operatorname{Var}(L).
\end{aligned}
```

This assumes nonnegative integer lead times and finite moments. Correlated demand or dependence between demand and lead time requires a different calculation.

## 3.8 Learning from historical data

Probability describes a model of demand. Statistics helps us estimate that model from observations.

Suppose actual uncensored demands over five days are 8, 12, 10, 6, and 14.

The sample mean is

```math
\bar{d}=\frac{1}{n}\sum_{t=1}^n d_t=10.
```

The sample variance is

```math
s^2=\frac{1}{n-1}\sum_{t=1}^n(d_t-\bar{d})^2=10.
```

Sample standard deviation is approximately 3.16. With iid observations, the sample mean estimates population mean and the sample variance is unbiased for population variance. These are estimates, not known population parameters.

### Method of moments and maximum likelihood

For iid Poisson demand, both methods give the sample mean as the estimate of the Poisson rate.

For observations d_1,...,d_n, the log-likelihood is

```math
\ell(\lambda)=-n\lambda+\left(\sum_t d_t\right)\log\lambda-\sum_t\log(d_t!).
```

Differentiating and solving gives the interior maximum at the sample mean when the sum of demand is positive. If every observation is zero, the maximum is at the boundary lambda = 0 (when included).

### Confidence intervals and hypothesis tests

Under iid normal observations with unknown variance, a two-sided confidence interval for mean demand is

```math
\bar{d}\pm t_{1-\alpha/2,n-1}\frac{s}{\sqrt{n}}.
```

It quantifies uncertainty in the estimated mean, not the range of future daily demand. A 95% confidence procedure covers the fixed true mean in 95% of repeated samples under its assumptions.

Alex may also test whether average demand has changed from 10. A one-sample t statistic is

```math
T=\frac{\bar{d}-10}{s/\sqrt{n}}.
```

A small p-value is evidence against the null model, not the probability that the null is true. Check independence, distributional assumptions and practical significance before changing replenishment policies.

## 3.9 Law of large numbers and central limit theorem

The law of large numbers explains why sample averages stabilize as the sample size increases under suitable conditions.

For iid observations with finite nonzero variance, the central limit theorem gives

```math
\frac{\sqrt{n}(\bar{D}_n-\mu)}{\sigma}\xrightarrow{d}N(0,1).
```

This does not mean individual demand observations become normally distributed. It describes the limiting distribution of the standardized sample mean.

## 3.10 The hidden problem: sales are not always demand

Alex had five bars, sold all five, and closed the shop. Was demand exactly five? We cannot tell: customers may have wanted more.

Under lost sales,

```math
S_t=\min(D_t,A_t),
```

where A_t is available inventory. Stockouts censor demand observations. Fitting a demand distribution directly to fulfilled sales can underestimate true demand.

Record stock availability and stockout information wherever possible. Demand recovery, censored likelihoods and forecasting under limited availability are advanced topics we will revisit.

## 3.11 Your first probability experiment in Python

This standard-library example calculates exact moments of the illustrative distribution, then simulates demand with a reproducible seed.

~~~python
import random
from math import sqrt
from statistics import mean

values = [6, 8, 10, 12, 14]
probabilities = [0.1, 0.2, 0.4, 0.2, 0.1]

mu = sum(d * p for d, p in zip(values, probabilities))
var = sum((d - mu) ** 2 * p for d, p in zip(values, probabilities))
rng = random.Random(42)
samples = rng.choices(values, weights=probabilities, k=10_000)

stock = 10
fulfilled = sum(min(d, stock) for d in samples)
print("Exact mean:", mu)
print("Exact standard deviation:", sqrt(var))
print("Simulated mean:", mean(samples))
print("Stockout probability:", sum(d > stock for d in samples) / len(samples))
print("Unit fill rate:", fulfilled / sum(samples))
~~~

**Predict before running:** Stockout probability should approach 0.3. Unit fill rate should approach 0.92, because expected lost sales are 0.8 units and expected demand is 10 units.

Try stocks of 8, 10, 12 and 14. Compare both service measures.

## 3.12 Check your understanding

1. For the demand table in Section 3.1, find P(D >= 12).
2. Explain why a 90th percentile is not the mean.
3. With independent daily demands having variance 9 and fixed lead time four days, find lead-time demand variance.
4. Why might the Poisson distribution be unsuitable for highly overdispersed demand?
5. Why is a confidence interval for the mean not a prediction interval for future demand?
6. How does positively correlated demand affect risk pooling?

<details>
<summary>Reveal answers</summary>

1. 0.3.
2. A quantile describes a cumulative probability threshold; the mean is a probability-weighted average.
3. 36, with standard deviation 6.
4. Poisson mean and variance must match.
5. Estimation uncertainty and future observation uncertainty are different.
6. Positive covariance increases aggregate variance relative to independence, weakening the diversification effect.

</details>

## Further reading

- Sheldon Ross, *A First Course in Probability*.
- Casella and Berger, *Statistical Inference*.
- Zipkin, *Foundations of Inventory Management*.

## Next chapter

Stochastic inventory models: how can Alex choose a good stock quantity when tomorrow's demand is uncertain?

**Status:** Introductory chapter, including illustrative scientific SVG diagrams and an embedded Python experiment. Standalone modules, execution tests, and more advanced inference exercises remain planned.
