SELECT
    hour_band,

    SUM(total_orders) AS total_orders,

    ROUND(SUM(contribution_margin), 2)
        AS total_contribution_margin,

    ROUND(
        SUM(contribution_margin) /
        NULLIF(SUM(total_orders), 0),
        2
    ) AS contribution_margin_per_order

FROM profitability_summary

GROUP BY hour_band;