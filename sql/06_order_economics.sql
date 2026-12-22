CREATE OR REPLACE TABLE rider_costs AS

SELECT
    CAST(hour AS INTEGER) AS hour,

    CAST(rider_cost_per_order AS DECIMAL(12,2))
        AS rider_cost

FROM raw_rider_costs;


CREATE OR REPLACE TABLE order_economics AS

WITH revenue_calculation AS (

    SELECT
        o.*,

        c.goods_margin *
            (o.gmv - o.discount)
            + o.delivery_fee
            AS net_revenue,

        r.rider_cost,

        c.packaging_cost

    FROM clean_orders o

    LEFT JOIN rider_costs r
        ON o.order_hour = r.hour

    CROSS JOIN cost_config c
)

SELECT
    *,

    rider_cost + packaging_cost
        AS variable_cost,

    net_revenue - rider_cost - packaging_cost
        AS margin_before_store_cost

FROM revenue_calculation;