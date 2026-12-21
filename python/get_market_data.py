import os
from datetime import date

import pandas as pd
import yfinance as yf

ticker = yf.Ticker("ELPE.AT")
info = ticker.info

data = {
    "Date pulled": date.today().isoformat(),
    "Price (EUR)": info.get("currentPrice"),
    "Market cap (EUR)": info.get("marketCap"),
    "Shares outstanding": info.get("sharesOutstanding"),
    "Beta (Yahoo)": info.get("beta"),
    "Currency": info.get("currency"),
}

os.makedirs("Data", exist_ok=True)
df = pd.DataFrame([data])
df.to_csv("Data/market_data.csv", index=False)

print(df.T)