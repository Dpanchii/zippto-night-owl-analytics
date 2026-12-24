import re
import pandas as pd

from app.data_access import (
    get_overview,
    get_city_profitability,
    get_experiment_summary,
    get_experiment_tests,
    get_experiment_additional_tests,
    get_weekly_lift,
    get_behaviour_summary,
    get_customer_segments,
    get_behaviour_tests,
    get_demand_forecast,
    get_city_forecast,
    get_forecast_models
)


def normalize_question(question):

    return " ".join(
        re.sub(
            r"[^\w\s]",
            " ",
            question.lower()
        ).split()
    )


def money(value):

    sign = "-" if value < 0 else ""

    return f"{sign}₹{abs(value):,.2f}"


def answer_finance(question):

    financial_questions = [
        "are night orders profitable",
        "what is the night margin",
        "how much money is zippto losing on night orders",
        "which city is closest to break even",
        "which city has the highest night demand",
        "show city level profitability"
    ]

    if question not in financial_questions:
        return None

    cities = get_city_profitability()

    total_margin = cities["contribution_margin"].sum()

    total_orders = cities["night_orders"].sum()

    margin_per_order = total_margin / total_orders

    source = (
        "DuckDB — order_economics and "
        "store_night_costs, launch weeks 1–8"
    )

    if question in [
        "are night orders profitable",
        "what is the night margin",
        "how much money is zippto losing on night orders"
    ]:

        status = (
            "loss-making" if total_margin < 0
            else "profitable" if total_margin > 0
            else "at break-even"
        )

        answer = (
            f"Night delivery is **{status}**.\n\n"
            f"- Total contribution margin: "
            f"**{money(total_margin)}**\n"
            f"- Margin per order: "
            f"**{money(margin_per_order)}**\n"
            f"- Total night orders: {total_orders:,}"
        )

    elif question == "which city is closest to break even":

        city = cities.loc[
            cities["margin_per_order"].abs().idxmin()
        ]

        answer = (
            f"**{city['city']}** is closest to "
            f"break-even, with a contribution margin "
            f"of {money(city['margin_per_order'])} "
            "per night order."
        )

    elif question == "which city has the highest night demand":

        city = cities.loc[
            cities["night_orders"].idxmax()
        ]

        answer = (
            f"**{city['city']}** recorded the highest "
            f"night demand with "
            f"{city['night_orders']:,.0f} orders."
        )

    else:

        answer = (
            "### City-Level Night Profitability\n\n"
            "| City | Orders | Margin per Order |\n"
            "|---|---:|---:|\n"
        )

        for row in cities.itertuples():

            answer += (
                f"| {row.city} | {row.night_orders:,} | "
                f"{money(row.margin_per_order)} |\n"
            )

    return {
        "answer": answer,
        "source": source
    }

def answer_experiment(question):

    supported_questions = [
        "did free delivery work",
        "show experiment results",
        "what is the order lift",
        "what is the incremental margin",
        "was the conversion improvement significant",
        "was there a novelty effect"
    ]

    if question not in supported_questions:
        return None

    summary = get_experiment_summary().set_index(
        "experiment_group"
    )

    tests = get_experiment_tests().set_index(
        "metric"
    )

    additional = get_experiment_additional_tests().set_index(
        "metric"
    )

    weekly = get_weekly_lift().sort_values("launch_week")

    control = summary.loc["control"]

    treatment = summary.loc["free_delivery"]

    frequency = tests.loc["night_orders"]

    margin = tests.loc["night_variable_margin"]

    conversion = additional.loc["conversion_difference"]

    aov = additional.loc["aov_difference"]

    lift = 100 * (
        treatment["orders_per_assigned_user"]
        / control["orders_per_assigned_user"] - 1
    )

    if question in [
        "did free delivery work",
        "show experiment results"
    ]:

        answer = (
            "### Experiment Results\n\n"
            "| Metric | Control | Free Delivery |\n"
            "|---|---:|---:|\n"
            f"| Assigned users | {control['assigned_users']:,.0f} | "
            f"{treatment['assigned_users']:,.0f} |\n"
            f"| Conversion | {control['conversion_pct']:.2f}% | "
            f"{treatment['conversion_pct']:.2f}% |\n"
            f"| Orders per user | {control['orders_per_assigned_user']:.4f} | "
            f"{treatment['orders_per_assigned_user']:.4f} |\n"
            f"| AOV | {money(control['aov'])} | "
            f"{money(treatment['aov'])} |\n"
            f"| Variable margin per user | "
            f"{money(control['variable_margin_per_user'])} | "
            f"{money(treatment['variable_margin_per_user'])} |\n\n"
            f"**Relative order lift:** {lift:.2f}%\n\n"
            f"**Incremental variable margin per user:** "
            f"{money(margin['difference'])}\n\n"
            "Free delivery increased order frequency, "
            "but reduced variable profitability. "
            "A broad rollout is not recommended "
            "without improving the economics."
        )

    elif question == "what is the order lift":

        answer = (
            f"Free delivery increased night order "
            f"frequency by **{lift:.2f}%**.\n\n"
            f"- Absolute increase: "
            f"{frequency['difference']:.4f} orders per user\n"
            f"- 95% confidence interval: "
            f"[{frequency['ci_lower']:.4f}, "
            f"{frequency['ci_upper']:.4f}]\n"
            f"- p-value: {frequency['p_value']:.3e}\n\n"
            "The increase is statistically significant."
        )

    elif question == "what is the incremental margin":

        answer = (
            f"Free delivery reduced variable margin "
            f"by **{money(abs(margin['difference']))}** "
            "per assigned user.\n\n"
            f"- 95% confidence interval: "
            f"[{money(margin['ci_lower'])}, "
            f"{money(margin['ci_upper'])}]\n"
            f"- p-value: {margin['p_value']:.3e}\n\n"
            "The negative margin effect is statistically "
            "significant."
        )

    elif question == "was the conversion improvement significant":

        answer = (
            "No. The experiment did not establish "
            "a statistically significant improvement "
            "in conversion.\n\n"
            f"- Conversion difference: "
            f"{conversion['difference'] * 100:.2f} "
            "percentage points\n"
            f"- p-value: {conversion['p_value']:.4f}\n"
            f"- 95% confidence interval: "
            f"[{conversion['ci_lower'] * 100:.2f}, "
            f"{conversion['ci_upper'] * 100:.2f}] "
            "percentage points\n\n"
            "The AOV confidence interval also includes zero."
        )

    else:

        first = weekly.iloc[0]

        last = weekly.iloc[-1]

        answer = (
            "The weekly results are consistent "
            "with a novelty effect.\n\n"
            f"- Week 1 relative uplift: "
            f"{first['lift_pct']:.2f}%\n"
            f"- Week 8 relative uplift: "
            f"{last['lift_pct']:.2f}%\n\n"
            "The initial treatment advantage largely "
            "disappeared by Week 8. This suggests that "
            "the early increase may not be sustainable.\n\n"
            "However, the descriptive trend alone does "
            "not establish a statistically significant "
            "novelty effect."
        )

    return {
        "answer": answer,
        "source": (
            "DuckDB — experiment_customer_metrics; "
            "validated statistical and weekly experiment "
            "results, launch weeks 1–8"
        )
    }

def answer_bonus(question):

    behaviour_questions = [
        "do night users order more during the day",
        "show customer behaviour",
        "do dual active customers order more"
    ]

    forecast_questions = [
        "what is the night demand forecast",
        "show city level demand forecast",
        "which forecasting model was selected"
    ]

    if question in behaviour_questions:

        summary = get_behaviour_summary().set_index(
            "customer_segment"
        )

        segments = get_customer_segments().set_index(
            "behaviour_type"
        )

        tests = get_behaviour_tests().set_index(
            "comparison"
        )

        day = summary.loc["Day-Only Users"]
        night = summary.loc["Night Users"]
        dual = segments.loc["Day and Night"]

        overall_test = tests.loc["Night vs Day Only"]

        dual_test = tests.loc[
            "Dual Active vs Day Only"
        ]

        difference = 100 * (
            night["avg_day_orders"]
            / day["avg_day_orders"] - 1
        )

        answer = (
            "### Daytime Customer Behaviour\n\n"
            "| Customer group | Avg. daytime orders |\n"
            "|---|---:|\n"
            f"| Day-only users | "
            f"{day['avg_day_orders']:.4f} |\n"
            f"| All night users | "
            f"{night['avg_day_orders']:.4f} |\n"
            f"| Dual-active users | "
            f"{dual['avg_day_orders']:.4f} |\n\n"
            f"Night users recorded "
            f"**{abs(difference):.2f}% fewer** "
            "daytime orders on average.\n\n"
            f"- Overall comparison p-value: "
            f"{overall_test['p_value']:.3e}\n"
            f"- Dual-active comparison p-value: "
            f"{dual_test['p_value']:.4f}\n\n"
            "Among customers active during both periods, "
            "no statistically significant difference "
            "in daytime order frequency was established.\n\n"
            "This is an observational comparison, "
            "not evidence of a causal effect."
        )

        return {
            "answer": answer,
            "source": (
                "Bonus 1 — validated customer behaviour "
                "and statistical report exports"
            )
        }

    if question in forecast_questions:

        weekly = get_demand_forecast()

        cities = get_city_forecast()

        models = get_forecast_models()

        best = models.loc[
            models["weekly_mae"].idxmin()
        ]

        if question == "what is the night demand forecast":

            answer = (
                "### Four-Week Night Demand Forecast\n\n"
                f"- Total forecast: "
                f"**{weekly['forecast_night_orders'].sum():,.0f} orders**\n"
                f"- Average weekly forecast: "
                f"{weekly['forecast_night_orders'].mean():,.0f}\n"
                f"- Weekly planning range: "
                f"{weekly['lower_planning_range'].min():,.0f}–"
                f"{weekly['upper_planning_range'].max():,.0f}\n"
                f"- Model: {best['model']}\n\n"
                f"Forecast period: "
                f"{weekly['week_start'].iloc[0]} to "
                f"{weekly['week_end'].iloc[-1]}.\n\n"
                "The planning range is based on validation "
                "errors and is not a formal prediction interval."
            )

        elif question == "show city level demand forecast":

            cities = cities.sort_values(
                "forecast_four_week_orders",
                ascending=False
            )

            answer = (
                "### City-Level Demand Forecast\n\n"
                "| City | Four-week orders | Share |\n"
                "|---|---:|---:|\n"
            )

            for row in cities.itertuples():

                answer += (
                    f"| {row.city} | "
                    f"{row.forecast_four_week_orders:,.0f} | "
                    f"{row.demand_share_pct:.2f}% |\n"
                )

            answer += (
                "\nThese are projected orders, "
                "not observed future demand."
            )

        else:

            answer = (
                f"**{best['model']}** was selected "
                "based on the lowest weekly validation MAE.\n\n"
                f"- Weekly MAE: {best['weekly_mae']:.2f}\n"
                f"- Daily MAE: {best['daily_mae']:.2f}\n"
                f"- Daily WAPE: {best['wape_pct']:.2f}%\n\n"
                "The model was compared against "
                "Weekday Average and Linear Trend models."
            )

        return {
            "answer": answer,
            "source": (
                "Bonus 2 — validated forecast, city allocation "
                "and model comparison exports"
            )
        }

    return None
def answer_question(question):

    question = normalize_question(question)

    bonus_result = answer_bonus(question)

    if bonus_result is not None:
        return bonus_result

    experiment_result = answer_experiment(question)

    if experiment_result is not None:
        return experiment_result

    financial_result = answer_finance(question)

    if financial_result is not None:
        return financial_result

    overview_questions = {

        "how many total orders": "total_orders",
        "how many orders": "total_orders",
        "total orders": "total_orders",

        "how many night orders": "night_orders",
        "night orders": "night_orders",

        "how many customers": "total_customers",
        "total customers": "total_customers",

        "what is the night order share": "night_share",
        "night order share": "night_share"
    }

    if question not in overview_questions:

        return {
            "answer": (
                "This question is not yet supported. "
                "Please select a business question "
                "from the sidebar and ask one question "
                "at a time."
            ),
            "source": ""
        }

    metrics = get_overview().iloc[0]

    metric = overview_questions[question]

    if metric == "total_orders":

        answer = (
            f"There were **{metrics['total_orders']:,.0f}** "
            "total post-launch orders."
        )

    elif metric == "night_orders":

        answer = (
            f"There were **{metrics['night_orders']:,.0f}** "
            "night orders."
        )

    elif metric == "total_customers":

        answer = (
            f"There were **{metrics['total_customers']:,.0f}** "
            "unique active customers."
        )

    else:

        total = metrics["total_orders"]

        share = (
            100 * metrics["night_orders"] / total
            if total > 0 else 0
        )

        answer = (
            f"Night orders accounted for **{share:.2f}%** "
            "of post-launch orders."
        )

    return {
        "answer": answer,
        "source": "DuckDB — clean_orders, launch weeks 1–8"
    }







