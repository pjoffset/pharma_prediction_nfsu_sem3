from flask import Flask, render_template
from datetime import date, timedelta

app = Flask(__name__)

# -----------------------------
# Hardcoded sample sales data
# -----------------------------
# Past sales for one medicine: Paracetamol 500mg
# You can explain in viva: "I used sample data of 10 days"
sales_data = [
    {"date": date(2025, 11, 1), "medicine_name": "Paracetamol 500mg", "quantity": 30},
    {"date": date(2025, 11, 2), "medicine_name": "Paracetamol 500mg", "quantity": 28},
    {"date": date(2025, 11, 3), "medicine_name": "Paracetamol 500mg", "quantity": 32},
    {"date": date(2025, 11, 4), "medicine_name": "Paracetamol 500mg", "quantity": 29},
    {"date": date(2025, 11, 5), "medicine_name": "Paracetamol 500mg", "quantity": 31},
    {"date": date(2025, 11, 6), "medicine_name": "Paracetamol 500mg", "quantity": 27},
    {"date": date(2025, 11, 7), "medicine_name": "Paracetamol 500mg", "quantity": 33},
    {"date": date(2025, 11, 8), "medicine_name": "Paracetamol 500mg", "quantity": 30},
    {"date": date(2025, 11, 9), "medicine_name": "Paracetamol 500mg", "quantity": 29},
    {"date": date(2025, 11, 10), "medicine_name": "Paracetamol 500mg", "quantity": 34},
]


def simple_moving_average_forecast(past_data, days_ahead=7, window=5):
    """
    Simple sales forecasting using Moving Average.

    Steps:
    1. Take last 'window' days of sales.
    2. Find average quantity.
    3. Use that as forecast for next 'days_ahead' days.
    """
    if not past_data:
        return []

    # Use last 'window' records (or all if less)
    if len(past_data) > window:
        used_data = past_data[-window:]
    else:
        used_data = past_data

    total = 0
    for row in used_data:
        total += row["quantity"]

    avg_qty = total / len(used_data)

    # Last known date
    last_date = past_data[-1]["date"]

    forecast_list = []
    for i in range(1, days_ahead + 1):
        future_date = last_date + timedelta(days=i)
        forecast_list.append(
            {
                "date": future_date,
                "forecast_quantity": round(avg_qty, 2)
            }
        )

    return forecast_list


@app.route("/")
def index():
    # We forecast for Paracetamol using hardcoded data
    days_to_predict = 7
    forecast_data = simple_moving_average_forecast(
        sales_data,
        days_ahead=days_to_predict,
        window=5
    )

    medicine_name = "Paracetamol 500mg"

    return render_template(
        "index.html",
        medicine_name=medicine_name,
        sales_data=sales_data,
        forecast_data=forecast_data,
        days_to_predict=days_to_predict
    )


if __name__ == "__main__":
    # For local run
    app.run(debug=True)
