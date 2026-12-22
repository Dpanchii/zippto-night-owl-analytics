CREATE OR REPLACE TABLE store_night_costs AS

WITH calendar AS (

    SELECT CAST(night_date AS DATE)
        AS night_date

    FROM GENERATE_SERIES(
        DATE '2026-09-28',
        DATE '2026-11-22',
        INTERVAL '1 day'
    ) AS t(night_date)

),

eligible_store_nights AS (

    SELECT
        s.store_id,
        s.city,
        d.night_date

    FROM raw_stores s

    CROSS JOIN calendar d

    WHERE CAST(s.night_enabled AS BOOLEAN)

),

night_demand AS (

    SELECT
        store_id,
        order_date,
        COUNT(*) AS night_orders

    FROM order_economics

    WHERE since_launch
      AND is_night

    GROUP BY store_id, order_date
)

SELECT
    s.store_id,
    s.city,
    s.night_date,

    COALESCE(n.night_orders, 0)
        AS night_orders,

    c.night_store_cost
        AS store_cost,

    CASE
        WHEN n.night_orders > 0
        THEN c.night_store_cost / n.night_orders
        ELSE NULL
    END AS store_cost_per_order

FROM eligible_store_nights s

LEFT JOIN night_demand n
    ON s.store_id = n.store_id
    AND s.night_date = n.order_date

CROSS JOIN cost_config c;