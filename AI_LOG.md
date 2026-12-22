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