# Unit Economics and Profitability Analysis

## Business Objective

Evaluate the financial sustainability of Zippto's night delivery operations across Bengaluru, Mumbai, Gurugram and Hyderabad.

## Analysis Period

28 September 2026 to 22 November 2026, covering 56 post-launch calendar days.

## Methodology

- Net revenue = 22% × (GMV − discount) + delivery fee.
- Rider costs are determined by the order hour in IST.
- Packaging cost is ₹7 per delivered order.
- Fixed night operating cost is ₹2,300 per eligible store per night.
- Contribution margin includes revenue less rider, packaging and applicable store operating costs.

## Fixed Cost Validation

A complete calendar spine was cross-joined with 16 night-enabled stores, generating 896 eligible store-nights.

Total fixed operating expenditure was ₹20,60,800.

No zero-order store-nights were observed. However, the implementation explicitly preserves operating costs for such nights if they occur.

## Day vs Night Profitability

| Metric | Day | Night |
|---|---:|---:|
| Orders | 144,383 | 29,343 |
| Average order value | ₹575.30 | ₹475.08 |
| Contribution margin per order | ₹97.17 | −₹21.52 |
| Total contribution margin | ₹1,40,30,313.76 | −₹6,31,513.43 |

## City-Level Night Profitability

| City | Margin per order | Total contribution margin |
|---|---:|---:|
| Bengaluru | −₹1.77 | −₹17,815.72 |
| Mumbai | −₹9.41 | −₹84,421.58 |
| Gurugram | −₹50.65 | −₹2,65,379.95 |
| Hyderabad | −₹52.14 | −₹2,63,896.17 |

## Key Findings

1. Night delivery is currently loss-making across all four cities.
2. Night orders generate positive variable contribution of approximately ₹48.71 per order before fixed store costs.
3. Fixed night operating expenditure is the primary driver of overall negative contribution.
4. Bengaluru is closest to break-even.
5. Hyderabad and Gurugram account for approximately 83.81% of total night contribution losses.

## Preliminary Business Recommendation

Investigate a city-specific operating strategy rather than applying a uniform expansion policy.

Bengaluru and Mumbai warrant further optimization analysis, while Hyderabad and Gurugram require closer examination of demand and store operating costs.

Final recommendations remain subject to experiment results, daytime spillover analysis and refund sensitivity analysis.

## Reproducibility

- `sql/06_order_economics.sql`
- `sql/07_store_night_costs.sql`
- `sql/08_profitability_summary.sql`
- `sql/business_questions/q06_contribution_margin.sql`
- `sql/business_questions/q07_worst_night_city.sql`
- `notebooks/03_unit_economics.ipynb`