CREATE OR REPLACE TABLE clean_orders AS

SELECT
    *,

    CAST(created_at_ist AS DATE)
        AS order_date,

    EXTRACT(HOUR FROM created_at_ist)::INTEGER
        AS order_hour,

    CASE
        WHEN EXTRACT(HOUR FROM created_at_ist) < 4
        THEN 'Night'
        ELSE 'Day'
    END AS hour_band,

    EXTRACT(HOUR FROM created_at_ist) < 4
        AS is_night,

    created_at_ist >= TIMESTAMP '2026-09-28 00:00:00'
        AS since_launch,

    CAST(
        FLOOR(
            DATE_DIFF(
                'day',
                DATE '2026-08-03',
                CAST(created_at_ist AS DATE)
            ) / 7.0
        ) + 1 AS INTEGER
    ) AS week_number,

    CASE
        WHEN created_at_ist >=
            TIMESTAMP '2026-09-28 00:00:00'
        THEN CAST(
            FLOOR(
                DATE_DIFF(
                    'day',
                    DATE '2026-09-28',
                    CAST(created_at_ist AS DATE)
                ) / 7.0
            ) + 1 AS INTEGER
        )
        ELSE NULL
    END AS launch_week,

    delivered_minutes <= promised_minutes
        AS is_on_time,

    refund_amount > 0
        AS is_refunded

FROM orders_reconciled;