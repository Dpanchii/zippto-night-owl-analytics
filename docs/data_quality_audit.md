# Data Quality Audit

## Objective

Prepare a reliable analytical dataset by resolving
duplicates, inconsistent city names, mixed timestamps,
test records and refund transactions before conducting
business analysis.

## Data Quality Issues and Resolutions

| Issue | Affected records | Resolution |
|---|---:|---|
| Mixed UTC and IST timestamps | 102,224 | Converted UTC timestamps to IST |
| Noncanonical city labels | 102,359 | Standardized using the store master |
| Exact duplicate records | 1,133 | Removed repeated records |
| Additional logical duplicates | 2,569 | Deduplicated using normalized business attributes |
| Raw test records | 917 | Identified using the test flag |
| Test records after deduplication | 900 | Excluded from business analysis |
| Unknown customer references | 917 | Resolved through test-record exclusion |
| Refund transactions | 10,005 | Aggregated and reconciled with original orders |
| Cancelled orders | 8,661 | Excluded from delivered-order analysis |
| Invalid timestamp conversions | 0 | Validated timestamp conversion |
| Invalid financial types | 0 | Validated decimal conversion |

## Sequential Row Reconciliation

| Transformation | Before | After | Reduction |
|---|---:|---:|---:|
| Normalization | 340,249 | 340,249 | 0 |
| Deduplication | 340,249 | 336,547 | 3,702 |
| Test-record exclusion | 336,547 | 335,647 | 900 |
| Refund reconciliation and delivered-order filtering | 335,647 | 316,981 | 18,666 |

Total records removed: 23,268.

Final analytical dataset: 316,981 delivered orders.

Issue counts are not necessarily mutually exclusive.
The sequential reconciliation avoids double-counting.

## Analytical Decisions

- All order timestamps were standardized to IST before
  defining the midnight-to-4 AM delivery window.
- City names were standardized using store IDs rather
  than relying on inconsistent order-level city labels.
- Refund transactions were attached to original
  delivered orders instead of being treated as
  independent purchases.
- Test and cancelled orders were excluded from
  operational and financial metrics.
- Source financial values and primary cost-sheet rules
  were preserved for profitability calculations.

## Validation

Row counts, timestamp conversions, financial types,
deduplication and customer references were checked
during the SQL transformation process.

The final analytical dataset was reconciled to
316,981 delivered orders.

## Reproducibility

- `notebooks/01_data_profiling.ipynb`
- `notebooks/02_sql_cleaning.ipynb`
- `sql/01_normalize_orders.sql`
- `sql/02_deduplicate_orders.sql`
- `sql/03_exclude_test_orders.sql`
- `sql/04_reconcile_refunds.sql`
- `sql/05_create_clean_orders.sql`
