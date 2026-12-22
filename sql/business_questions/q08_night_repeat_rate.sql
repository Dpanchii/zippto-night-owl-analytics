WITH customer_night_orders AS (

    SELECT
        customer_id,
        COUNT(*) AS night_orders

    FROM clean_orders

    WHERE since_launch
      AND is_night

    GROUP BY customer_id
)

SELECT
    COUNT(*) AS night_customers,

    COUNT(*) FILTER (
        WHERE night_orders >= 2
    ) AS repeat_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE night_orders >= 2
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS night_repeat_rate_pct

FROM customer_night_orders;