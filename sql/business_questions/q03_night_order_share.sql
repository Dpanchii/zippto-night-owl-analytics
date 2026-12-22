SELECT
    COUNT(*) AS total_orders,

    COUNT(*) FILTER (
        WHERE is_night
    ) AS night_orders,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE is_night
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS night_share_pct

FROM clean_orders

WHERE since_launch;