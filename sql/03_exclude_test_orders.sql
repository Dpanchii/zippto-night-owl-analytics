CREATE OR REPLACE TABLE orders_valid AS

SELECT *
FROM orders_deduplicated
WHERE is_test = FALSE;