import pytest

from app.qa_engine import answer_question

from app.data_access import (
    get_city_profitability,
    get_experiment_summary,
    get_customer_segments,
    get_demand_forecast,
    get_city_forecast
)


@pytest.mark.parametrize(
    "question, expected",
    [
        # Business overview
        ("How many total orders?", "173,726"),
        ("How many night orders?", "29,343"),
        ("How many customers?", "37,580"),
        ("What is the night order share?", "16.89%"),

        # Unit economics
        ("Are night orders profitable?", "-₹631,513.43"),
        ("What is the night margin?", "-₹21.52"),
        ("Which city is closest to break-even?", "Bengaluru"),
        ("Which city has the highest night demand?", "10,070"),
        ("Show city-level profitability", "-₹52.14"),

        # Experiment analysis
        ("Did free delivery work?", "14.85%"),
        ("Show experiment results", "21,098"),
        ("What is the order lift?", "1.661e-10"),
        ("What is the incremental margin?", "12.48"),
        (
            "Was the conversion improvement significant?",
            "0.3773"
        ),
        ("Was there a novelty effect?", "-0.03%"),

        # Customer behaviour
        (
            "Do night users order more during the day?",
            "13.34%"
        ),
        ("Show customer behaviour", "3.4391"),
        ("Do dual-active customers order more?", "0.6620"),

        # Demand forecasting
        ("What is the night demand forecast?", "14,152"),
        ("Show city-level demand forecast", "4,892"),
        ("Which forecasting model was selected?", "4.09%")
    ]
)
def test_supported_questions(question, expected):

    result = answer_question(question)

    assert isinstance(result, dict)

    assert expected in result["answer"]

    assert result.get("source")


def test_question_normalization():

    result = answer_question(
        "  HOW MANY CUSTOMERS?!  "
    )

    assert "37,580" in result["answer"]


def test_unsupported_question():

    result = answer_question(
        "What is Docker?"
    )

    assert "not yet supported" in result["answer"].lower()


def test_multiple_questions():

    result = answer_question(
        "How many customers? What is the night order share?"
    )

    assert "not yet supported" in result["answer"].lower()


def test_city_profitability_reconciliation():

    cities = get_city_profitability()

    assert len(cities) == 4

    assert cities["night_orders"].sum() == 29343

    assert cities["fixed_store_cost"].sum() == pytest.approx(
        2060800
    )

    assert cities["contribution_margin"].sum() == pytest.approx(
        -631513.43, abs=0.05
    )

    assert (cities["margin_per_order"] < 0).all()


def test_experiment_reconciliation():

    experiment = get_experiment_summary()

    assert experiment["assigned_users"].sum() == 42000

    assert experiment["night_orders"].sum() == 29343

    assert set(experiment["experiment_group"]) == {
        "control",
        "free_delivery"
    }


def test_customer_behaviour_reconciliation():

    customers = get_customer_segments()

    assert customers["total_customers"].sum() == 37580

    assert customers["total_day_orders"].sum() == 144383

    assert customers["total_night_orders"].sum() == 29343


def test_forecast_reconciliation():

    weekly = get_demand_forecast()

    cities = get_city_forecast()

    assert len(weekly) == 4

    assert weekly["forecast_night_orders"].sum() == 14152

    assert cities["forecast_four_week_orders"].sum() == 14152

    assert (
        weekly["lower_planning_range"]
        <= weekly["forecast_night_orders"]
    ).all()

    assert (
        weekly["upper_planning_range"]
        >= weekly["forecast_night_orders"]
    ).all()

    