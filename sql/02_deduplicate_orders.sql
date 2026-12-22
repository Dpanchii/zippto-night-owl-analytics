CREATE OR REPLACE TABLE orders_deduplicated AS

WITH ranked_orders AS (

    SELECT
        *,

        ROW_NUMBER() OVER (

            PARTITION BY
                order_id,
                customer_id,
                store_id,
                rider_id,
                city,
                created_at_ist,
                status,
                gmv,
                discount,
                delivery_fee,
                promo_code,
                promised_minutes,
                delivered_minutes,
                is_test

            ORDER BY
                CASE
                    WHEN source_system = 'app' THEN 0
                    ELSE 1
                END,
                original_created_at,
                original_city,
                source_system

        ) AS row_num

    FROM orders_normalized
)

SELECT * EXCLUDE (row_num)
FROM ranked_orders
WHERE row_num = 1;