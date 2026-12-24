# Zippto Night Owl Analytics

## Problem Statement

Zippto launched midnight-to-4 AM grocery delivery
across four cities. This project evaluates whether
night delivery is financially sustainable and
whether free delivery builds customer habits.

## Business Objectives

- Clean and validate raw transactional data.
- Evaluate night versus day unit economics.
- Answer 12 core business questions.
- Analyse the free-delivery A/B experiment.
- Build an interactive Power BI dashboard.
- Forecast night delivery demand.
- Provide evidence-based recommendations to the CFO.

## Technology Stack

- Python
- SQL
- DuckDB
- Pandas
- Jupyter Notebook
- Power BI
- DAX
- Git and GitHub

## Project Status

In development.

## Author

Deepanshi Singh
## Bonus 1 — Daytime Customer Behaviour

Analysed the daytime purchasing behaviour
of 37,580 post-launch customers.

Key findings:

- Night users placed 13.34% fewer daytime orders.
- 86.31% of night users also ordered during the day.
- Dual-active users placed 0.41% more daytime
  orders, a statistically insignificant difference.
- Mumbai showed the strongest observed
  dual-active daytime ordering frequency.
- Night delivery served 1,228 night-only customers.

The analysis includes city-level comparisons,
statistical significance, confidence intervals
and sensitivity analysis.

Notebook:
notebooks/06_bonus_daytime_customer_behaviour.ipynb

Results:
report/bonus/

## Bonus 2 — Night Demand Forecasting

Developed a four-week night demand forecast
using 56 days of historical data.

- Compared Seasonal Naive, Weekday Average
  and Linear Trend forecasting models.
- Selected Seasonal Naive based on validation
  performance.
- Achieved daily WAPE of 4.09% and weekly
  MAE of 32 orders.
- Forecast 14,152 night orders over four weeks.
- Developed city-level forecasts and
  empirical demand planning ranges.

Notebook:
notebooks/07_bonus_night_demand_forecast.ipynb

Results:
report/bonus/

## Bonus 3 — Ask the Data

Developed a Streamlit-based, rule-based analytical chatbot
that retrieves validated business insights from DuckDB
and analytical report exports.

### Supported Analysis

- Business overview and order metrics
- City-level profitability
- Free-delivery experiment analysis
- Customer daytime purchasing behaviour
- Four-week night demand forecast

### Features

- 21 predefined analytical questions
- Categorised question selection
- Source references for analytical responses
- Unsupported question handling
- Read-only database access

### Running the Application

Install the required dependencies and ensure the local
DuckDB analytical database has been created.

```bash
python -m streamlit run app/ask_data.py
```

### Validation

All 28 automated tests passed, covering supported
questions, input normalization, unsupported questions,
financial reconciliation and analytical consistency.

```bash
python -m pytest tests/test_ask_data.py -v
```

### Limitations

The application supports predefined analytical questions
rather than unrestricted natural-language SQL generation.
Forecasts relate to the dataset's forecast horizon.