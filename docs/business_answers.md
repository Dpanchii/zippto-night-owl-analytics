Question	    Answer	           Query file
Q1	    316,981, after validation q01_delivered_orders.sql
Q10	         3,702	q10_duplicates_removed.sql
Q11	            102,224	      q11_utc_records.sql

# Zippto Night Owl — Business Answers

## Analysis Definitions

- Night: 00:00–04:00 IST, excluding 04:00.
- Post-launch period: 28 September–22 November 2026.
- Cleaned delivered orders only.
- Net GMV accounts for reconciled refunds.
- Contribution margin includes applicable fixed night operating costs.

## Answer Table

| Question | Answer | SQL Query |
|---|---|---|
| Q1. Cleaned delivered orders | 316,981 | `q01_delivered_orders.sql` |
| Q2. Net GMV ranking | 1. Bengaluru: ₹3,21,23,771.74; 2. Mumbai: ₹2,91,64,027.49; 3. Gurugram: ₹1,70,17,372.66; 4. Hyderabad: ₹1,68,15,852.52 | `q02_net_gmv_by_city.sql` |
| Q3. Night order share | 16.89% (29,343 of 173,726 orders) | `q03_night_order_share.sql` |
| Q4. Average order value | Night: ₹475.08; Day: ₹575.30 | `q04_average_order_value.sql` |
| Q5. On-time delivery | Night: 80.31%; Day: 66.58% | `q05_on_time_delivery.sql` |
| Q6. Contribution margin per order | Night: −₹21.52; Day: ₹97.17 | `q06_contribution_margin.sql` |
| Q7. Worst night city | Hyderabad: −₹52.14 per order | `q07_worst_night_city.sql` |
| Q8. Night repeat rate | 85.72% (7,687 of 8,968 customers) | `q08_night_repeat_rate.sql` |
| Q9. Refund rate | Night: 2.72%; Day: 1.81% | `q09_refund_rate.sql` |
| Q10. Duplicates removed | 3,702 | `q10_duplicates_removed.sql` |
| Q11. Raw UTC records | 102,224 | `q11_utc_records.sql` |
| Q12. Experiment lift | Pending M4 experiment analysis | To be implemented |

## Reproducibility

All implemented SQL queries are available in `sql/business_questions/`.

The notebook `notebooks/04_business_questions.ipynb` executes the queries, validates question coverage and exports aggregated results to `report/business_answers/`.

## Preliminary Business Findings

Night delivery has strong repeat usage and better on-time performance than daytime delivery. However, lower average order values, higher refund rates and negative contribution margins create financial sustainability concerns.

The free-delivery experiment will be evaluated before making a final recommendation.

Question	Answer	SQL query
Q12 — Experiment lift	Control: 0.6501 orders/user; Free delivery: 0.7467 orders/user; Absolute lift: 0.0966; Relative lift: 14.85%	q12_experiment_lift.sql