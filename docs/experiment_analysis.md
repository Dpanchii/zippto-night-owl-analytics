# Zippto Night Owl — A/B Experiment Analysis

## Experiment Objective

Evaluate whether free night delivery increases customer demand sufficiently to justify the associated reduction in delivery fee revenue.

The experiment covers eight weeks, from 28 September to 22 November 2026.

## Assignment and Randomization

A total of 42,000 customers were assigned to two experimental groups:

| Group | Assigned customers | Allocation |
|---|---:|---:|
| Control | 20,902 | 49.77% |
| Free delivery | 21,098 | 50.23% |

No duplicate assignments, invalid assignments or unknown customers were identified. All customers were assigned on the launch date.

## Sample Ratio Mismatch

A chi-square goodness-of-fit test was conducted assuming an intended 50:50 allocation.

The resulting p-value was 0.3389, indicating no statistically significant sample ratio mismatch under this assumption.

The intended allocation ratio was not explicitly specified in the project requirements.

## Pre-launch Balance

The city-level chi-square independence test produced a p-value of 0.4925.

Standardized mean differences:

| Metric | SMD |
|---|---:|
| Pre-launch orders | −0.0021 |
| Pre-launch GMV | −0.0061 |
| Customer tenure | −0.0255 |

All absolute SMD values were below 0.1, supporting observed baseline comparability between groups.

## Intent-to-Treat Methodology

The analysis uses one observation per assigned customer, including customers who placed no night orders.

The customer-level dataset contains 42,000 unique customers, including 33,032 customers with zero night orders.

All 29,343 post-launch night orders were reconciled against the cleaned order dataset.

Fixed night operating costs of ₹20,60,800 were also reconciled.

## Experiment Performance

| Metric | Control | Free delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Converted customers | 4,426 | 4,542 |
| Conversion rate | 21.18% | 21.53% |
| Night orders | 13,589 | 15,754 |
| Orders per assigned user | 0.6501 | 0.7467 |
| AOV | ₹474.54 | ₹475.54 |
| Delivery fees per user | ₹16.25 | ₹0.00 |
| Variable margin per user | ₹40.30 | ₹27.82 |
| Allocated contribution per user | −₹5.41 | −₹24.58 |

The relative lift in night orders per assigned customer was 14.85%.

## Statistical Significance and Confidence Intervals

Customer-level Welch's t-tests, a two-proportion Z-test and customer-level bootstrap resampling were used to evaluate treatment effects.

The significance level was 5%, with 95% confidence intervals.

| Metric | Treatment effect | 95% CI | p-value |
|---|---:|---:|---:|
| Conversion | +0.353 pp | [−0.431, 1.137] pp | 0.3773 |
| Night orders per user | +0.0966 | [0.0670, 0.1262] | 1.66e-10 |
| AOV | +₹0.99 | [−₹3.90, ₹6.10] | Not calculated |
| Variable margin per user | −₹12.48 | [−₹14.16, −₹10.80] | 5.50e-48 |
| Allocated contribution per user | −₹19.17 | [−₹20.50, −₹17.84] | 4.88e-174 |
| Day orders per user | +0.0326 | [−0.0260, 0.0912] | 0.2752 |

The increase in order frequency and the decline in variable margin are statistically significant.

Conversion and AOV differences do not provide sufficient evidence of improvement.

The AOV confidence interval was estimated using 2,000 bootstrap iterations with a fixed random seed of 42.

## Incremental Profitability

The control group was used to estimate the counterfactual performance of the treatment population.

| Metric | Estimated impact |
|---|---:|
| Incremental night orders | 2,037.57 |
| Incremental variable margin | −₹2,63,247.90 |
| Estimated foregone delivery fees | ₹3,42,910.63 |
| Net margin cost per incremental order | ₹129.20 |

Free delivery generated additional demand but reduced variable profitability.

Variable margin is used for incremental decision-making under the assumption that store operating costs remain unchanged.

Fully allocated contribution margin is reported separately for financial sustainability assessment.

## Weekly Novelty Effect

| Launch week | Order frequency lift |
|---|---:|
| 1 | 36.57% |
| 2 | 27.19% |
| 3 | 12.05% |
| 4 | 14.42% |
| 5 | 10.19% |
| 6 | 12.51% |
| 7 | 7.47% |
| 8 | −0.03% |

The combined lift declined from 31.90% in weeks 1–2 to 3.67% in weeks 7–8.

This pattern is consistent with a novelty effect and suggests that the promotional benefit may not persist.

The weekly comparison is descriptive and does not independently establish statistical significance of the decline.

## Daytime Spillover

Daytime order frequency increased from 3.4213 to 3.4539 orders per assigned customer.

The difference was not statistically significant (p = 0.2752).

There is insufficient evidence that free night delivery changes daytime demand.

## Limitations

- The intended experiment allocation ratio was not explicitly documented.
- Observed balance checks cannot prove correct randomization.
- The experiment covers only eight weeks.
- Secondary outcomes are exploratory, with no multiple-testing adjustment.
- Weekly novelty analysis is descriptive.
- AOV is conditional on realized orders and may reflect changes in purchasing composition.
- Shared store operating costs are accounting allocations rather than necessarily incremental treatment costs.
- Long-term customer lifetime value and capacity effects are not established.

## Business Recommendation

Do not expand blanket free night delivery under the current economic model.

Although the promotion increased night order frequency by 14.85%, it significantly reduced variable profitability, did not demonstrate a significant conversion improvement and exhibited declining weekly effectiveness.

Consider targeted incentives, minimum basket thresholds and city-specific pricing experiments instead.

Any future promotion should be evaluated against incremental contribution margin, customer retention and sustained demand rather than order growth alone.

## Reproducibility

- `sql/09_experiment_customer_metrics.sql`
- `sql/10_weekly_experiment_metrics.sql`
- `sql/business_questions/q12_experiment_lift.sql`
- `notebooks/05_experiment_analysis.ipynb`
- `report/experiment/`