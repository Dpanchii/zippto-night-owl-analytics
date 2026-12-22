SELECT
    hour_band,

    COUNT(*) AS total_orders,

    COUNT(*) FILTER (
        WHERE is_on_time
    ) AS on_time_orders,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE is_on_time
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS on_time_pct

FROM clean_orders

WHERE since_launch

GROUP BY hour_band

ORDER BY hour_band;