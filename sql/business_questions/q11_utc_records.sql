SELECT COUNT(*) AS utc_records
FROM raw_orders
WHERE created_at LIKE '%Z';