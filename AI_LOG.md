# AI Usage and Validation Log

## Purpose

Document AI-assisted technical guidance, independent verification and analytical decisions throughout the project.

## Entry 01 — 21 December 2026

### Task
Project initialization and development environment setup.

### AI Assistance
Consulted AI for guidance on technology selection, project organization, Git configuration and version control practices.

### Independent Implementation and Validation
Manually configured Git, initialized the local repository and created the project structure in VS Code. Verified the setup through terminal commands and file inspection.

### Limitations
AI assistance at this stage was limited to planning and technical setup. No dataset analysis or business conclusions have been generated.

### Final Decision
Selected DuckDB and SQL for data processing, Python for statistical analysis, and Power BI for business intelligence and visualization.

## Entry 02 — 22 December 2026

### Task
Timestamp normalization, city standardization and data quality validation.

### AI Assistance
Consulted AI for guidance on handling mixed UTC and IST timestamps, using store master data for city standardization, and designing validation checks for the SQL transformation pipeline.

### Independent Implementation and Validation
Implemented the normalization queries in DuckDB and validated the results against the raw dataset.

Verified store ID uniqueness, referential integrity, timestamp formats and row count preservation before accepting the transformation.

### Incorrect AI Suggestion
During the preliminary interpretation of city frequency counts, AI reported that 92,359 records contained noncanonical city labels.

This figure was incorrect.

### Verification Method
Executed a SQL query joining the raw orders table with the store master using `store_id` and counted records where the original city differed from the standardized city.

The query returned 102,359 affected records out of 340,249 raw records.

SELECT COUNT(*) AS city_rows_affected
FROM raw_orders o
LEFT JOIN raw_stores s
    ON o.store_id = s.store_id
WHERE o.city <> s.city;

### Impact of the Error
The preliminary AI-generated figure underestimated the affected records by 10,000. Using it without verification would have produced an inaccurate data quality report.

### Corrective Action
Used the SQL-generated count of 102,359 as the authoritative result instead of relying on the preliminary AI calculation.

### Final Decision
Retained the validated store master mapping for city standardization. All reported analytical counts must be reproducible through SQL queries and independently checked before inclusion in the final report.

### Key Learning
AI is useful for technical guidance and identifying potential analytical approaches, but its numerical claims must be verified against source data. Final analytical decisions remain the responsibility of the analyst.

## Entry 03 — Unit Economics and Profitability

### AI Assistance

Used AI guidance to understand contribution margin, design the order-level economics pipeline and construct a calendar spine for fixed night operating costs.

### Independent Validation

Executed SQL queries to validate rider cost uniqueness, order counts, missing financial values, eligible store-night combinations and fixed cost reconciliation.

Confirmed that 896 eligible store-nights generated ₹20,60,800 in fixed operating expenditure.

### Analytical Judgment

Retained the separate store-night cost table rather than relying exclusively on order-level cost allocation.

Although the dataset contained no zero-order store-nights, the calendar-based implementation ensures that operating expenses would not disappear if a store received no orders.

### Final Decision

Used the official cost-sheet revenue formula for the primary profitability analysis. Refund-adjusted profitability is treated separately as a sensitivity scenario.

### Key Learning

Financial calculations must preserve the correct data granularity, reconcile against source costs and distinguish documented business rules from analytical assumptions.

## Entry 04 — Experiment Analysis and Statistical Validation

### Where AI helped

AI assisted with experiment methodology, customer-level intent-to-treat analysis, randomization checks, statistical testing, bootstrap confidence intervals and weekly treatment-effect analysis.

### How the suggestions were validated

- Reconciled all 42,000 assigned customers.
- Included customers with zero night orders.
- Reconciled all 29,343 night orders against the cleaned dataset.
- Verified allocated fixed operating costs against the store-night cost table.
- Executed statistical tests using SciPy.
- Used reproducible bootstrap resampling for AOV uncertainty.
- Compared early and late experiment performance.

### Assumptions and limitations

AI suggested a sample ratio mismatch test assuming a 50:50 allocation. The project requirements did not explicitly confirm this ratio. The assumption was therefore documented rather than presented as a confirmed experiment design parameter.

### Analytical judgment

The positive order frequency lift was not treated as sufficient evidence of business success.

Incremental variable profitability was evaluated separately from allocated contribution margin to distinguish incremental treatment economics from shared fixed operating costs.

The declining weekly lift was interpreted as evidence consistent with a novelty effect rather than definitive statistical proof.

### Key learning

Statistical significance, business significance and long-term sustainability are distinct considerations when evaluating an experiment.

## Entry 05 — Customer Behaviour Analysis

AI assisted with customer segmentation,
statistical methodology and visualization.

I verified the customer-level aggregation
against the cleaned dataset and reconciled
all 173,726 post-launch orders.

The initial comparison indicated lower daytime
frequency among night users. I examined an
alternative comparison excluding night-only
customers and tested both results statistically.

I retained the sensitivity analysis and
distinguished observational findings from
causal conclusions.

## Entry 06 — Demand Forecasting

AI assisted with identifying suitable
forecasting methods and evaluation metrics.

I validated historical demand, implemented
a chronological train-validation split and
compared three forecasting models.

I selected Seasonal Naive based on its
lower forecast error rather than model
complexity.

I also compared alternative demand estimates
and documented the limitations of the
empirical planning range.

## Bonus 3 — Chatbot Development and Validation

### AI Assistance

Used AI guidance for structuring the data access layer,
question matching and automated test design.

### Independent Validation

Validated chatbot responses against existing SQL results,
DuckDB tables, statistical reports and forecast outputs.

### Incorrect AI-Assisted Integration

During the integration of additional analytical modules,
the original response logic for basic and unsupported
questions was unintentionally omitted.

The initial automated test run identified seven failures
out of 28 tests.

### Corrective Action

Restored the missing response logic, retained the original
validated numerical expectations and reran the test suite.

All 28 tests passed.

### Key Learning

AI-assisted code changes require regression testing to
ensure that new functionality does not break previously
working features.

## Public Chatbot Deployment

When Streamlit Community Cloud encountered an account
access issue, AI assisted with adapting the chatbot
for public deployment through GitHub Pages.

The public version uses validated aggregate results
rather than exposing the original database.

I tested the published interface and confirmed its
accessibility and supported business responses.
