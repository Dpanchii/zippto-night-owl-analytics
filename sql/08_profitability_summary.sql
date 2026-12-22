CREATE OR REPLACE TABLE profitability_summary AS

WITH order_summary AS (

    SELECT
        city,
        hour_band,

        COUNT(*) AS total_orders,

        SUM(gmv) AS gross_gmv,
        SUM(net_gmv) AS net_gmv,
        SUM(refund_amount) AS total_refunds,

        SUM(net_revenue) AS total_revenue,
        SUM(rider_cost) AS total_rider_cost,
        SUM(packaging_cost) AS total_packaging_cost,

        SUM(margin_before_store_cost)
            AS margin_before_store_cost

    FROM order_economics

    WHERE since_launch

    GROUP BY city, hour_band
),

fixed_costs AS (

    SELECT
        city,
        SUM(store_cost) AS total_store_cost

    FROM store_night_costs

    GROUP BY city
),

combined AS (

    SELECT
        o.*,

        CASE
            WHEN o.hour_band = 'Night'
            THEN COALESCE(f.total_store_cost, 0)
            ELSE 0
        END AS total_store_cost

    FROM order_summary o

    LEFT JOIN fixed_costs f
        ON o.city = f.city
)

SELECT
    *,

    margin_before_store_cost - total_store_cost
        AS contribution_margin,

    (
        margin_before_store_cost - total_store_cost
    ) / NULLIF(total_orders, 0)
        AS contribution_margin_per_order

FROM combined;