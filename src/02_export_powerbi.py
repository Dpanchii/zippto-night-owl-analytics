import duckdb
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = (
    PROJECT_ROOT / "data" /
    "processed" / "zippto.duckdb"
)

EXPORT_PATH = PROJECT_ROOT / "powerbi" / "exports"

EXPORT_PATH.mkdir(
    parents=True,
    exist_ok=True
)

con = duckdb.connect(
    str(DB_PATH),
    read_only=True
)

print("Database connected successfully")
orders_query = """
SELECT
    o.city,
    o.order_date,
    o.order_hour,
    o.hour_band,
    o.week_number,
    o.launch_week,
    o.since_launch,

    e.experiment_group,

    DENSE_RANK() OVER (
        ORDER BY o.customer_id
    ) AS customer_key,

    o.gmv,
    o.discount,
    o.delivery_fee,
    o.refund_amount,
    o.net_gmv,
    o.net_revenue,

    o.rider_cost,
    o.packaging_cost,

    o.margin_before_store_cost,

    COALESCE(s.store_cost_per_order, 0)
        AS allocated_store_cost,

    o.margin_before_store_cost
        - COALESCE(s.store_cost_per_order, 0)
        AS contribution_margin,

    CAST(o.is_on_time AS INTEGER)
        AS on_time_flag,

    CAST(o.is_refunded AS INTEGER)
        AS refunded_flag

FROM order_economics o

LEFT JOIN raw_experiment e
    ON o.customer_id = e.customer_id

LEFT JOIN store_night_costs s
    ON o.store_id = s.store_id
    AND o.order_date = s.night_date
    AND o.is_night
    AND o.since_launch
"""

fact_orders = con.execute(
    orders_query
).df()

print("FactOrders:", fact_orders.shape)

dim_date = con.execute("""
    SELECT DISTINCT
        order_date,
        week_number,
        launch_week,
        since_launch,

        EXTRACT(YEAR FROM order_date)
            AS year,

        EXTRACT(MONTH FROM order_date)
            AS month,

        DAYNAME(order_date)
            AS day_name

    FROM clean_orders

    ORDER BY order_date
""").df()
dim_city = con.execute("""
    SELECT DISTINCT city
    FROM raw_stores
    ORDER BY city
""").df()

dim_hour = con.execute("""
    SELECT
        hour AS order_hour,

        CASE
            WHEN hour < 4 THEN 'Night'
            ELSE 'Day'
        END AS hour_band

    FROM GENERATE_SERIES(0, 23) AS t(hour)
""").df()

store_nights = con.execute("""
    SELECT
        city,
        night_date,
        COUNT(*) AS store_nights,
        SUM(night_orders) AS night_orders,
        SUM(store_cost) AS total_store_cost,

        SUM(
            CASE
                WHEN night_orders = 0
                THEN store_cost
                ELSE 0
            END
        ) AS unallocated_store_cost

    FROM store_night_costs

    GROUP BY city, night_date

    ORDER BY city, night_date
""").df()

dim_experiment = con.execute("""
    SELECT DISTINCT experiment_group
    FROM raw_experiment
    ORDER BY experiment_group
""").df()

experiment_summary = con.execute("""
    SELECT
        experiment_group,
        city,

        COUNT(*) AS assigned_users,

        SUM(
            CAST(night_converted AS INTEGER)
        ) AS converted_users,

        SUM(night_orders) AS night_orders,

        SUM(night_gmv) AS night_gmv,

        SUM(night_variable_margin)
            AS variable_margin,

        SUM(night_contribution_margin)
            AS contribution_margin

    FROM experiment_customer_metrics

    GROUP BY experiment_group, city

    ORDER BY experiment_group, city
""").df()

weekly_experiment = con.execute("""
    SELECT *
    FROM weekly_experiment_metrics
    ORDER BY launch_week, experiment_group
""").df()

tables = {
    "FactOrders": fact_orders,
    "DimDate": dim_date,
    "DimCity": dim_city,
    "DimHour": dim_hour,
    "DimExperiment": dim_experiment,
    "FactStoreNight": store_nights,
    "ExperimentSummary": experiment_summary,
    "WeeklyExperiment": weekly_experiment
}

for name, df in tables.items():

    path = EXPORT_PATH / f"{name}.csv"

    df.to_csv(
        path,
        index=False
    )

    print(
        f"{name}: {len(df):,} rows exported"
    )

    assert len(fact_orders) == 316981

post_launch = fact_orders[
    fact_orders["since_launch"] == True
]

night = post_launch[
    post_launch["hour_band"] == "Night"
]

day = post_launch[
    post_launch["hour_band"] == "Day"
]

assert len(post_launch) == 173726
assert len(night) == 29343
assert len(day) == 144383

assert len(dim_hour) == 24

assert experiment_summary[
    "assigned_users"
].sum() == 42000

assert store_nights[
    "total_store_cost"
].sum() == 2060800

assert abs(
    night["allocated_store_cost"].sum()
    + store_nights["unallocated_store_cost"].sum()
    - 2060800
) < 0.01

print("\nValidation Results")
print("-" * 40)

print("Total orders:", len(fact_orders))
print("Night orders:", len(night))
print("Day orders:", len(day))

print(
    "Night AOV:",
    round(night["gmv"].mean(), 2)
)

print(
    "Night margin per order:",
    round(
        (
            night["contribution_margin"].sum()
            - store_nights[
                "unallocated_store_cost"
            ].sum()
        ) / len(night),
        2
    )
)

print(
    "Day margin per order:",
    round(day["contribution_margin"].mean(), 2)
)

print("\nAll validation checks passed")

con.close()