CREATE OR REPLACE TABLE weekly_experiment_metrics AS

WITH weeks AS (

    SELECT UNNEST(
        GENERATE_SERIES(1, 8)
    ) AS launch_week
),

assignments AS (

    SELECT
        experiment_group,
        COUNT(*) AS assigned_users

    FROM raw_experiment

    GROUP BY experiment_group
),

weekly_orders AS (

    SELECT
        o.launch_week,
        e.experiment_group,

        COUNT(*) AS night_orders,

        COUNT(DISTINCT o.customer_id)
            AS converted_users,

        SUM(o.gmv) AS gmv,

        SUM(o.margin_before_store_cost)
            AS variable_margin

    FROM order_economics o

    JOIN raw_experiment e
        ON o.customer_id = e.customer_id

    WHERE o.since_launch
      AND o.is_night

    GROUP BY
        o.launch_week,
        e.experiment_group
)

SELECT
    w.launch_week,
    a.experiment_group,
    a.assigned_users,

    COALESCE(o.night_orders, 0)
        AS night_orders,

    COALESCE(o.converted_users, 0)
        AS converted_users,

    COALESCE(o.night_orders, 0)
        / a.assigned_users
        AS orders_per_user,

    COALESCE(o.converted_users, 0)
        * 100.0 / a.assigned_users
        AS conversion_pct,

    COALESCE(o.variable_margin, 0)
        / a.assigned_users
        AS variable_margin_per_user

FROM weeks w

CROSS JOIN assignments a

LEFT JOIN weekly_orders o
    ON w.launch_week = o.launch_week
    AND a.experiment_group = o.experiment_group;