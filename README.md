# HELLENiQ ENERGY (ELPE) – DCF Valuation

**Live dashboard:** https://elpe-dcf.streamlit.app

A discounted cash flow (DCF) valuation of HELLENiQ ENERGY Holdings (ELPE.AT), built in **Excel** (main model) and **Python** (data pull, own beta, sensitivity analysis, reverse DCF).

> **Valuation date:** 20–21 December 2026 (share price 17.15 €, net debt as of 30 Sep 2026).
> This is a student project. It is **not investment advice**.

## Result

| | |
|---|---|
| Value per share (base case) | **33.77 €** |
| Share price (20 Dec 2026) | 17.15 € |
| Difference | +97% |
| Enterprise value | 11,878 €m |
| Terminal value share of EV | 82% |

With my assumptions the DCF gives 33.8 € per share versus 17.15 € on the market. The result is very sensitive to the WACC and to the cash flow forecast, so it should be read as "undervalued *under my assumptions*", not as proof that the stock is undervalued.

Scenarios (only the benchmark refining margin changes): Bear 4.5 USD/bbl → 19.78 €, Base 7.0 USD/bbl → 33.77 €, Bull 10.0 USD/bbl → 50.55 €.

## Key assumptions

- Forecast 2027–2032, end-of-year discounting, terminal growth g = 2%
- Free cash flow = EBIT × (1 − tax) + D&A − CapEx − ΔNWC, tax 22% (Greek statutory rate)
- WACC 6.07%: risk-free 4.05% (Greek 10Y), equity risk premium 4.20% (Damodaran), own beta 0.682 (5y weekly regression vs GD.AT), Blume-adjusted 0.787 → cost of equity 7.36%; after-tax cost of debt 3.49%; weights from market cap and debt
- Net debt 1,506 €m, minorities 61.1 €m, 305.3m shares

## Sensitivity: value per share (€) by WACC and terminal growth

| WACC \ g | 1.0% | 1.5% | 2.0% | 2.5% | 3.0% |
|---|---|---|---|---|---|
| 5.0% | 36.29 | 41.37 | 48.16 | 57.66 | 71.91 |
| 6.07% | 27.20 | 30.12 | **33.76** | 38.42 | 44.60 |
| 7.0% | 21.94 | 23.90 | 26.26 | 29.14 | 32.74 |
| 8.0% | 17.85 | 19.21 | 20.80 | 22.68 | 24.93 |
| 9.0% | 14.80 | 15.78 | 16.91 | 18.21 | 19.72 |
| 10.0% | 12.43 | 13.17 | 14.00 | 14.94 | 16.01 |

![Value per share vs WACC](Charts/value_vs_wacc.png)

## Reverse DCF: what does the market price imply?

Keeping the model's cash flows fixed and solving for the input that returns the market price of 17.15 €:

- **Implied WACC: 8.93%** (instead of 6.07%, with g = 2%)
- **Implied terminal growth: −2.06%** (instead of +2%, with WACC = 6.07%)

So the market price is consistent with either a much higher discount rate or with cash flows shrinking after 2032. This gap is the main thing to question in the model.

## Limitations

- The beta (0.79) and cost of equity (7.36%) look low for a cyclical refiner; the market-implied WACC is 8.93%.
- CapEx falling from 650 to 430 €m is my own assumption (not company guidance) while EBITDA stays flat, which lifts free cash flow.
- Terminal value is 82% of EV (12.1x EBITDA 2032 vs ~6.0x for the market today).
- The benchmark refining margin is held constant at 7 USD/bbl; the company gap of 1.93 USD/bbl comes from only 2023–2025.
- Change in working capital is set to zero (it was a cash inflow of 147.5 €m in 2025 and 124.0 €m in 2024).
- Statutory 22% tax; windfall taxes and the effective rate are not modelled.
- Net debt at 30 Sep 2026 (leases excluded); Q4 2026 is ignored; constant WACC and book-value debt weights.
- Scenarios vary only the refining margin.

## Repository structure

```
Excel/    HelleniQ_DCF.xlsx   main model (Assumptions, Forecast, WACC, DCF, Sources sheets)
python/   dcf_model.py        reproduces the Excel DCF (matches to 8 decimals)
          sensitivity.py      WACC × g table and chart
          implied_wacc.py     reverse DCF (bisection)
          calc_beta.py        own beta from weekly returns
          get_market_data.py  price and market cap from Yahoo Finance
          dump_model.py       exports model cells to a text file (debugging)
          app.py              Streamlit dashboard (sliders, sensitivity table, reverse DCF)
Data/     market data and the sensitivity table (csv)
Charts/   value_vs_wacc.png
Notes/    DCF_Notes.docx      methodology notes
requirements.txt   Python dependencies (needed for the live dashboard)
```

## How to run

Python 3 with `openpyxl`, `pandas` and `matplotlib` (plus `streamlit` for the dashboard, and the Yahoo Finance package used by `get_market_data.py`). Install the main dependencies with `py -m pip install -r requirements.txt`.

```
py python/dcf_model.py        # checks Python = Excel value
py python/sensitivity.py      # sensitivity table + chart
py python/implied_wacc.py     # market-implied WACC and growth
py -m streamlit run python/app.py
```

The scripts read the saved values of `Excel/HelleniQ_DCF.xlsx`, so save the workbook in Excel before re-running after any change.

## Sources

Listed with page references in the **Sources** sheet of the Excel file: HELLENiQ ENERGY Annual Report 2025 and Annual Financial Report 2025, 3Q/9M 2026 results, Yahoo Finance, Trading Economics (risk-free rate), Damodaran (equity risk premium). The source PDFs are not redistributed.

---
Author: Ioannis Panagopoulos · [LinkedIn](https://www.linkedin.com/in/ioannispanagopoulos/)