SELECT
    (SELECT COUNT(*) FROM raw_orders)
    -
    (SELECT COUNT(*) FROM orders_deduplicated)
    AS duplicates_removed;