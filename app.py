from datetime import date, datetime

from flask import Flask, render_template, request

import read_value_yf

app = Flask(__name__)

DEFAULT_TICKER = "GOOGL"
DEFAULT_START_DATE = "2020-01-01"


@app.route("/")
def index():
    today = date.today().isoformat()
    start_date = request.args.get("start_date", DEFAULT_START_DATE)
    end_date = request.args.get("end_date", today)

    error = None
    table = None
    executed_at = None

    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)

        if start > end:
            error = "La fecha inicial no puede ser posterior a la fecha final."
        else:
            data = read_value_yf.get_stock_data(
                start_date, DEFAULT_TICKER, end_date
            )
            executed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if data.empty:
                error = "No se encontraron datos para el rango seleccionado."
            else:
                table = data.to_html(classes="stock-table", border=0)
    except ValueError:
        error = "Formato de fecha invalido. Usa el formato AAAA-MM-DD."

    return render_template(
        "index.html",
        table=table,
        error=error,
        start_date=start_date,
        end_date=end_date,
        ticker=DEFAULT_TICKER,
        executed_at=executed_at,
    )


if __name__ == "__main__":
    print(f"{datetime.now()}")
    app.run(host="0.0.0.0")
