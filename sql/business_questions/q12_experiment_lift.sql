WITH group_metrics AS (

    SELECT
        experiment_group,
        COUNT(*) AS assigned_users,
        SUM(night_orders) AS night_orders,
        AVG(night_orders) AS orders_per_user

    FROM experiment_customer_metrics

    GROUP BY experiment_group
)

SELECT
    c.assigned_users AS control_users,
    t.assigned_users AS treatment_users,

    c.night_orders AS control_orders,
    t.night_orders AS treatment_orders,

    ROUND(c.orders_per_user, 4)
        AS control_orders_per_user,

    ROUND(t.orders_per_user, 4)
        AS treatment_orders_per_user,

    ROUND(
        t.orders_per_user - c.orders_per_user,
        4
    ) AS absolute_lift,

    ROUND(
        100.0 *
        (t.orders_per_user - c.orders_per_user)
        / NULLIF(c.orders_per_user, 0),
        2
    ) AS relative_lift_pct

FROM group_metrics c

CROSS JOIN group_metrics t

WHERE c.experiment_group = 'control'
  AND t.experiment_group = 'free_delivery';