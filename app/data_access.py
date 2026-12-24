import duckdb
import pandas as pd

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = (
    PROJECT_ROOT / "data" /
    "processed" / "zippto.duckdb"
)


def run_query(sql, params=None):

    if not DB_PATH.is_file():

        raise FileNotFoundError(
            f"Database not found: {DB_PATH}"
        )

    with duckdb.connect(
        str(DB_PATH),
        read_only=True
    ) as con:

        return con.execute(
            sql,
            params or []
        ).df()


def get_overview():

    return run_query("""
        SELECT
            COUNT(*) AS total_orders,

            COUNT(DISTINCT customer_id)
                AS total_customers,

            COUNT(*) FILTER (
                WHERE is_night
            ) AS night_orders,

            COUNT(*) FILTER (
                WHERE NOT is_night
            ) AS day_orders

        FROM clean_orders

        WHERE since_launch = TRUE
          AND launch_week BETWEEN 1 AND 8
    """)

def get_city_profitability():

    return run_query("""
        WITH night_economics AS (

            SELECT
                city,

                COUNT(*) AS night_orders,

                SUM(margin_before_store_cost)
                    AS variable_margin

            FROM order_economics

            WHERE since_launch = TRUE
              AND is_night = TRUE
              AND launch_week BETWEEN 1 AND 8

            GROUP BY city
        ),

        fixed_costs AS (

            SELECT
                city,

                SUM(store_cost)
                    AS fixed_store_cost

            FROM store_night_costs

            WHERE night_date BETWEEN
                DATE '2026-09-28'
                AND DATE '2026-11-22'

            GROUP BY city
        )

        SELECT
            n.city,

            n.night_orders,

            n.variable_margin,

            f.fixed_store_cost,

            n.variable_margin
                - f.fixed_store_cost
                AS contribution_margin,

            (
                n.variable_margin
                - f.fixed_store_cost
            ) / NULLIF(n.night_orders, 0)
                AS margin_per_order

        FROM night_economics n

        LEFT JOIN fixed_costs f
            ON n.city = f.city

        ORDER BY margin_per_order DESC
    """)

def get_experiment_summary():

    return run_query("""
        SELECT
            experiment_group,

            COUNT(*) AS assigned_users,

            SUM(night_orders) AS night_orders,

            100.0 * SUM(
                CAST(night_converted AS INTEGER)
            ) / COUNT(*) AS conversion_pct,

            AVG(night_orders)
                AS orders_per_assigned_user,

            SUM(night_gmv)
                / NULLIF(SUM(night_orders), 0)
                AS aov,

            AVG(night_variable_margin)
                AS variable_margin_per_user

        FROM experiment_customer_metrics

        GROUP BY experiment_group

        ORDER BY experiment_group
    """)
def get_experiment_tests():

    return pd.read_csv(
        PROJECT_ROOT
        / "report"
        / "experiment"
        / "statistical_results.csv"
    )


def get_experiment_additional_tests():

    return pd.read_csv(
        PROJECT_ROOT
        / "report"
        / "experiment"
        / "additional_statistical_results.csv"
    )


def get_weekly_lift():

    return pd.read_csv(
        PROJECT_ROOT
        / "report"
        / "experiment"
        / "weekly_lift.csv"
    )
def get_behaviour_summary():

    return pd.read_csv(
        PROJECT_ROOT / "report" / "bonus"
        / "b01_segment_summary.csv"
    )


def get_customer_segments():

    return pd.read_csv(
        PROJECT_ROOT / "report" / "bonus"
        / "b01_behaviour_summary.csv"
    )


def get_behaviour_tests():

    return pd.read_csv(
        PROJECT_ROOT / "report" / "bonus"
        / "b01_statistical_results.csv"
    )


def get_demand_forecast():

    return pd.read_csv(
        PROJECT_ROOT / "report" / "bonus"
        / "b02_weekly_forecast.csv"
    )


def get_city_forecast():

    return pd.read_csv(
        PROJECT_ROOT / "report" / "bonus"
        / "b02_city_forecast.csv"
    )


def get_forecast_models():

    return pd.read_csv(
        PROJECT_ROOT / "report" / "bonus"
        / "b02_model_comparison.csv"
    )


