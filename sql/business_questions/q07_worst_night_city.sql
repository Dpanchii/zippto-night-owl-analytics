SELECT
    city,
    total_orders,

    ROUND(contribution_margin, 2)
        AS total_margin,

    ROUND(contribution_margin_per_order, 2)
        AS margin_per_order

FROM profitability_summary

WHERE hour_band = 'Night'

ORDER BY contribution_margin_per_order ASC

LIMIT 1;