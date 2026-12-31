# Importing the yfinance package
import sys
from datetime import date

import yfinance as yf


def get_stock_data(sd, stock, ed=None):
    """Retorna un pandas DataFrame con datos de un stock entre sd y ed."""
    if ed is None:
        ed = date.today()
    return yf.download(stock, sd, ed)


def test(ticker="GOOGL", start_date="2020-01-01", end_date=None):
    return get_stock_data(start_date, ticker, end_date)


if __name__ == "__main__":
    ticker = "GOOGL"
    if len(sys.argv) == 2:
        ticker = sys.argv[1]
    print(f"Se recuperara informacion del stock ${ticker}")
    data = test(ticker)
    print(data.tail())
