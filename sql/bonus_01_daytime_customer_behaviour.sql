-- Bonus 01: Daytime Customer Behaviour

WITH customer_activity AS (

    SELECT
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

    GROUP BY customer_id
),

customer_segments AS (

    SELECT
        *,

        CASE
            WHEN night_orders > 0
            THEN 'Night Users'
            ELSE 'Day-Only Users'
        END AS customer_segment

    FROM customer_activity
)

SELECT
    customer_segment,

    COUNT(*) AS total_customers,

    SUM(day_orders) AS total_day_orders,

    SUM(night_orders) AS total_night_orders,

    ROUND(AVG(day_orders), 4)
        AS avg_day_orders_per_customer,

    MEDIAN(day_orders)
        AS median_day_orders,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE day_orders > 0
        ) / COUNT(*),
        2
    ) AS daytime_active_pct

FROM customer_segments

GROUP BY customer_segment

ORDER BY customer_segment;