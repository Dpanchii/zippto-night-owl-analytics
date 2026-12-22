CREATE OR REPLACE TABLE orders_normalized AS

SELECT
    o.order_id,
    o.customer_id,
    o.store_id,
    o.rider_id,

    o.city AS original_city,
    s.city AS city,

    o.created_at AS original_created_at,

    CASE
        WHEN o.created_at LIKE '%Z'
        THEN CAST(
            REPLACE(o.created_at, 'Z', '')
            AS TIMESTAMP
        ) + INTERVAL '330 minutes'

        ELSE CAST(o.created_at AS TIMESTAMP)

    END AS created_at_ist,

    o.source_system,
    UPPER(TRIM(o.status)) AS status,

    CAST(o.gmv AS DECIMAL(12, 2)) AS gmv,
    CAST(o.discount AS DECIMAL(12, 2)) AS discount,

    CAST(o.delivery_fee AS DECIMAL(12, 2))
        AS delivery_fee,

    o.promo_code,

    CAST(o.promised_minutes AS INTEGER)
        AS promised_minutes,

    CAST(o.delivered_minutes AS DOUBLE)
        AS delivered_minutes,

    CAST(o.is_test AS BOOLEAN) AS is_test

FROM raw_orders o

LEFT JOIN raw_stores s
    ON o.store_id = s.store_id;
    