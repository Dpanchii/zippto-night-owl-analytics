CREATE OR REPLACE TABLE refunds_aggregated AS

SELECT
    REGEXP_REPLACE(
        order_id, '-R$', ''
    ) AS original_order_id,

    SUM(-gmv) AS refund_amount,

    COUNT(*) AS refund_count

FROM orders_valid

WHERE status = 'REFUNDED'

GROUP BY 1;


CREATE OR REPLACE TABLE orders_reconciled AS

SELECT
    o.*,

    COALESCE(r.refund_amount, 0)
        AS refund_amount,

    COALESCE(r.refund_count, 0)
        AS refund_count,

    o.gmv - COALESCE(r.refund_amount, 0)
        AS net_gmv

FROM orders_valid o

LEFT JOIN refunds_aggregated r
    ON o.order_id = r.original_order_id

WHERE o.status = 'DELIVERED';