# Zippto Night Owl Analytics

An end-to-end business intelligence and statistical
analysis project evaluating the profitability,
customer behaviour and growth potential of
Zippto's night delivery operations.

Author:Deepanshi Singh

## Live Project Links

- [Power BI Dashboard](https://app.powerbi.com/view?r=eyJrIjoiYTFiMDcxYTgtNDk2YS00Nzc3LTgzYTctMWVlNzM5YzUxMjU2IiwidCI6IjM4ZjYyOTI2LTc1NTktNGFlZi04NGFlLWNiNWUxNzI0MDZmYiJ9)
- [Ask the Data — Public Chatbot](https://dpanchii.github.io/zippto-night-owl-analytics/ask-data/)
## Business Problem

Zippto introduced midnight-to-4 AM grocery delivery
across four cities and conducted a free-delivery
experiment to evaluate customer adoption.

The project investigates whether these operations
are financially sustainable and whether the
promotion creates lasting customer demand.

## Executive Findings

- Night delivery recorded 29,343 post-launch orders
  but generated a negative contribution margin
  of ₹21.52 per order.
- Bengaluru is closest to break-even, followed by
  Mumbai.
- Free delivery increased night order frequency
  by 14.85% but reduced variable margin by
  ₹12.48 per assigned user.
- Promotional uplift declined to approximately
  zero by Week 8.

## Business Recommendation

Avoid a blanket expansion of free night delivery.

Prioritize targeted operating and pricing
experiments in cities closest to break-even,
while addressing demand and fixed-cost challenges
in the weaker markets.

[Read the CFO decision memo](docs/CFO_Memo.pdf)

## Mandatory Deliverables

| Deliverable | Documentation |
|---|---|
| M1 — Data quality | [Data Quality Audit](docs/data_quality_audit.md) |
| M2 — Unit economics | [Unit Economics](docs/unit_economics.md) |
| M3 — Business questions | [Answer Table](docs/business_answers.md) |
| M4 — Experiment readout | [Experiment Analysis](docs/experiment_analysis.md) |
| M5 — Interactive dashboard | Live Power BI link above |
| M6 — CFO memo | [Decision Memo](docs/CFO_Memo.pdf) |
| M7 — AI judgment | [AI Usage and Validation Log](AI_LOG.md) |

## Bonus Analyses

### 1. Daytime Customer Behaviour

Evaluated daytime purchasing behaviour across
37,580 post-launch customers.

Night users placed 13.34% fewer daytime orders
on average. Among dual-active customers, the
difference was not statistically significant.

[Analysis notebook](notebooks/06_bonus_daytime_customer_behaviour.ipynb)

### 2. Night Demand Forecast

Compared Seasonal Naive, Weekday Average
and Linear Trend forecasting models.

Seasonal Naive was selected based on validation
performance, achieving 4.09% daily WAPE and
a weekly MAE of 32 orders.

The four-week forecast projected 14,152 night orders.

[Forecast notebook](notebooks/07_bonus_night_demand_forecast.ipynb)


## Live Project Links

- [Power BI Dashboard](https://app.powerbi.com/view?r=eyJrIjoiYTFiMDcxYTgtNDk2YS00Nzc3LTgzYTctMWVlNzM5YzUxMjU2IiwidCI6IjM4ZjYyOTI2LTc1NTktNGFlZi04NGFlLWNiNWUxNzI0MDZmYiJ9)
- [Ask the Data — Public Chatbot](https://dpanchii.github.io/zippto-night-owl-analytics/ask-data/)

### 3. Ask the Data Chatbot

An interactive, rule-based business analytics chatbot covering:

- Business performance and customer metrics
- City-level unit economics and profitability
- Experiment results and statistical significance
- Daytime customer behaviour
- Four-week night demand forecasting

The original application uses Python, Streamlit and DuckDB.
The public version uses HTML, CSS, JavaScript and validated
aggregate results, hosted through GitHub Pages.

The public deployment does not expose raw transaction data
or customer-level information.


## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Database | DuckDB |
| Data Processing | Pandas, NumPy |
| Statistical Analysis | SciPy |
| Visualization | Matplotlib |
| Business Intelligence | Power BI, DAX |
| Application Development | Streamlit |
| Public Web Interface | HTML, CSS, JavaScript |
| Deployment | GitHub Pages |
| Automated Testing | Pytest |
| Analytical Development | Jupyter Notebook |
| Development Environment | VS Code |
| Version Control | Git, GitHub |

## Repository Structure

- `src/` — Data ingestion and Power BI exports
- `sql/` — Analytical transformation and business queries
- `notebooks/` — Reproducible analytical workflows
- `docs/` — Business findings and decision documents
- `report/` — Aggregated analytical outputs
- `app/` — Interactive analytics chatbot
- `tests/` — Automated validation

## Reproducing the Analysis

Clone the repository and install dependencies:

```bash
python -m pip install -r requirements.txt
```

Place the original project dataset in `data/raw/`.

Required source files:

- orders.csv
- customers.csv
- stores.csv
- riders.csv
- experiment_assignment.csv
- cost_rider_by_hour.csv
- cost_sheet.json

Initialize the local database:

```bash
python src/01_load_data.py
```

Run the notebooks in this dependency order:

1. 01_data_profiling.ipynb
2. 02_sql_cleaning.ipynb
3. 03_unit_economics.ipynb
4. 05_experiment_analysis.ipynb
5. 04_business_questions.ipynb
6. 06_bonus_daytime_customer_behaviour.ipynb
7. 07_bonus_night_demand_forecast.ipynb

The experiment notebook precedes the business
question notebook because Question 12 depends on
the experiment analytical table.

### Run the Chatbot

```bash
python -m streamlit run app/ask_data.py
```

### Run Validation Tests

```bash
python -m pytest tests/test_ask_data.py -v
```

## Data Privacy and Limitations

Raw datasets, credentials and the local database
are not included in the repository.

The experiment covers an eight-week observation period.
Long-term retention and promotional sustainability
require additional evidence.

Forecasts describe the original dataset's forecast
horizon and are not live demand predictions.

The chatbot uses predefined question matching rather
than unrestricted natural-language SQL generation.

## Project Status

Completed.
