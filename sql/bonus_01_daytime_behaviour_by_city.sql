WITH customer_activity AS (

    SELECT
        city,
        customer_id,

        COUNT(*) FILTER (
            WHERE is_night
        ) AS night_orders,

        COUNT(*) FILTER (
            WHERE NOT is_night
        ) AS day_orders

    FROM clean_orders

    WHERE since_launch = TRUE
      AND launch_week BETWEEN 1 AND 8
      AND customer_id IS NOT NULL

    GROUP BY city, customer_id
)

SELECT
    city,

    COUNT(*) FILTER (
        WHERE night_orders > 0
    ) AS night_users,

    COUNT(*) FILTER (
        WHERE night_orders = 0
    ) AS day_only_users,

    ROUND(
        AVG(day_orders) FILTER (
            WHERE night_orders > 0
        ), 4
    ) AS night_users_avg_day_orders,

    ROUND(
        AVG(day_orders) FILTER (
            WHERE night_orders = 0
        ), 4
    ) AS day_only_avg_day_orders,

    ROUND(
        AVG(day_orders) FILTER (
            WHERE night_orders > 0
              AND day_orders > 0
        ), 4
    ) AS dual_active_avg_day_orders

FROM customer_activity

GROUP BY city

ORDER BY city;