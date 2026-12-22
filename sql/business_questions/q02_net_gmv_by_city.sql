WITH city_gmv AS (

    SELECT
        city,
        SUM(gmv) AS gross_gmv,
        SUM(refund_amount) AS refunded_gmv,
        SUM(net_gmv) AS net_gmv

    FROM clean_orders

    WHERE since_launch

    GROUP BY city
)

SELECT
    RANK() OVER (
        ORDER BY net_gmv DESC
    ) AS city_rank,

    city,
    ROUND(gross_gmv, 2) AS gross_gmv,
    ROUND(refunded_gmv, 2) AS refunded_gmv,
    ROUND(net_gmv, 2) AS net_gmv

FROM city_gmv

ORDER BY city_rank;