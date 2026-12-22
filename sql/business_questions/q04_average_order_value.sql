SELECT
    hour_band,

    COUNT(*) AS total_orders,

    ROUND(SUM(gmv), 2) AS gross_gmv,

    ROUND(AVG(gmv), 2) AS aov

FROM clean_orders

WHERE since_launch

GROUP BY hour_band

ORDER BY hour_band;