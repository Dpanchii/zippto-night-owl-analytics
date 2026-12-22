CREATE OR REPLACE TABLE experiment_customer_metrics AS

WITH customer_orders AS (

    SELECT
        o.customer_id,

        COUNT(*) FILTER (
            WHERE NOT o.since_launch
        ) AS pre_launch_orders,

        SUM(o.gmv) FILTER (
            WHERE NOT o.since_launch
        ) AS pre_launch_gmv,

        COUNT(*) FILTER (
            WHERE o.since_launch
              AND o.is_night
        ) AS night_orders,

        COUNT(*) FILTER (
            WHERE o.since_launch
              AND NOT o.is_night
        ) AS post_launch_day_orders,

        SUM(o.gmv) FILTER (
            WHERE o.since_launch
              AND o.is_night
        ) AS night_gmv,

        SUM(o.delivery_fee) FILTER (
            WHERE o.since_launch
              AND o.is_night
        ) AS night_delivery_fees,

        SUM(o.margin_before_store_cost) FILTER (
            WHERE o.since_launch
              AND o.is_night
        ) AS night_variable_margin,

        SUM(
            COALESCE(s.store_cost_per_order, 0)
        ) FILTER (
            WHERE o.since_launch
              AND o.is_night
        ) AS allocated_store_cost

    FROM order_economics o

    LEFT JOIN store_night_costs s
        ON o.store_id = s.store_id
        AND o.order_date = s.night_date
        AND o.is_night
        AND o.since_launch

    GROUP BY o.customer_id
)

SELECT
    e.customer_id,
    e.experiment_group,
    c.city,

    CAST(e.assigned_at AS DATE) AS assigned_at,

    CAST(c.signup_date AS DATE) AS signup_date,

    COALESCE(o.pre_launch_orders, 0)
        AS pre_launch_orders,

    COALESCE(o.pre_launch_gmv, 0)
        AS pre_launch_gmv,

    COALESCE(o.night_orders, 0)
        AS night_orders,

    COALESCE(o.night_orders, 0) > 0
        AS night_converted,

    COALESCE(o.post_launch_day_orders, 0)
        AS post_launch_day_orders,

    COALESCE(o.night_gmv, 0)
        AS night_gmv,

    COALESCE(o.night_delivery_fees, 0)
        AS night_delivery_fees,

    COALESCE(o.night_variable_margin, 0)
        AS night_variable_margin,

    COALESCE(o.allocated_store_cost, 0)
        AS allocated_store_cost,

    COALESCE(o.night_variable_margin, 0)
        - COALESCE(o.allocated_store_cost, 0)
        AS night_contribution_margin

FROM raw_experiment e

JOIN raw_customers c
    ON e.customer_id = c.customer_id

LEFT JOIN customer_orders o
    ON e.customer_id = o.customer_id;