import os

import numpy as np
import yfinance as yf

STOCK = "ELPE.AT"
INDEX = "GD.AT"

rows = []
for period, interval in [("5y", "1wk"), ("3y", "1wk"), ("2y", "1wk"), ("5y", "1mo")]:
    data = yf.download(
        [STOCK, INDEX], period=period, interval=interval,
        auto_adjust=True, progress=False,
    )["Close"].dropna()
    r = data.pct_change().dropna()
    n = len(r)
    beta = r[STOCK].cov(r[INDEX]) / r[INDEX].var()
    corr = r[STOCK].corr(r[INDEX])
    r2 = corr ** 2
    se = beta * np.sqrt((1 / r2 - 1) / (n - 2))  # standard error of beta
    adj = 0.67 * beta + 0.33
    rows.append((period, interval, n, beta, se, r2, adj))

print(f"{'Period':<7}{'Freq':<6}{'Obs':>5}{'Beta':>8}{'StdErr':>8}{'R2':>7}{'Adj':>8}")
for p, i, n, b, s, r2, a in rows:
    print(f"{p:<7}{i:<6}{n:>5}{b:>8.3f}{s:>8.3f}{r2:>7.3f}{a:>8.3f}")

os.makedirs("Data", exist_ok=True)