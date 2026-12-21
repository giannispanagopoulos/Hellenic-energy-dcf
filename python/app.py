import pandas as pd
import streamlit as st
from dcf_model import load_inputs, dcf_value

# Constants from the Assumptions sheet
BARRELS_M = 109.95   # million barrels processed per year
FX = 1.13            # USD per EUR
TAX = 0.22
BASE_MARGIN = 7.0    # USD/bbl, base case
DELTA_FCF = BARRELS_M / FX * (1 - TAX)   # EUR m per 1 USD/bbl (~75.9)


@st.cache_data
def get_inputs():
    return load_inputs()


x = get_inputs()

st.title("HELLENiQ ENERGY (ELPE) – DCF dashboard")
st.caption("Student project, not investment advice. Valuation date 20-21 Dec 2026.")

st.sidebar.header("Assumptions")
wacc = st.sidebar.slider("WACC (%)", 5.0, 10.0, x["wacc"] * 100, 0.05, format="%.2f") / 100
g = st.sidebar.slider("Terminal growth g (%)", 0.0, 3.0, x["g"] * 100, 0.1, format="%.1f") / 100
margin = st.sidebar.slider("Refining margin (USD/bbl)", 3.0, 12.0, BASE_MARGIN, 0.5)

if wacc <= g:
    st.error("WACC must be higher than g.")
    st.stop()

fcf = [cf + (margin - BASE_MARGIN) * DELTA_FCF for cf in x["fcf"]]
value = dcf_value(fcf, wacc, g, x["net_debt"], x["minorities"], x["shares"])
upside = value / x["price"] - 1

c1, c2, c3 = st.columns(3)
c1.metric("Value per share", f"{value:.2f} €")
c2.metric("Market price", f"{x['price']:.2f} €")
c3.metric("Upside", f"{upside:+.0%}")

st.caption(f"Excel base case: {x['excel_value']:.2f} €")

def implied_wacc(fcf, g, net_debt, minorities, shares, price):
    low, high = g + 0.001, 0.30
    for _ in range(100):
        mid = (low + high) / 2
        v = dcf_value(fcf, mid, g, net_debt, minorities, shares)
        if v > price:
            low = mid    # value still above price -> WACC must be higher
        else:
            high = mid
    return (low + high) / 2


st.subheader("Value per share vs WACC")
waccs = [w / 10000 for w in range(500, 1201, 25)]   # 5.00% ... 10.00%
values = [dcf_value(fcf, w, g, x["net_debt"], x["minorities"], x["shares"]) for w in waccs]
chart = pd.DataFrame({
    "WACC (%)": [w * 100 for w in waccs],
    "Value per share": values,
    "Market price": [x["price"]] * len(waccs),
}).set_index("WACC (%)")
st.line_chart(chart)

st.subheader("Reverse DCF")
iw = implied_wacc(fcf, g, x["net_debt"], x["minorities"], x["shares"], x["price"])
r1, r2 = st.columns(2)
r1.metric("Market-implied WACC", f"{iw:.2%}")
r2.metric("Your WACC", f"{wacc:.2%}")
st.caption("The WACC at which the model value equals the market price, "
           "given the current g and refining margin.")

st.subheader("Sensitivity: value per share (WACC × g)")
wacc_grid = [0.05, 0.0607, 0.07, 0.08, 0.09, 0.10]
g_grid = [0.01, 0.015, 0.02, 0.025, 0.03]
table = pd.DataFrame(
    [[dcf_value(fcf, w, gg, x["net_debt"], x["minorities"], x["shares"])
      for gg in g_grid] for w in wacc_grid],
    index=[f"WACC {w:.2%}" for w in wacc_grid],
    columns=[f"g {gg:.1%}" for gg in g_grid],
)
st.dataframe(table.style.format("{:.2f}").background_gradient(cmap="RdYlGn", axis=None))

st.subheader("Scenarios (refining margin only)")
sc = st.columns(3)
for col, (name, m) in zip(sc, [("Bear", 4.5), ("Base", 7.0), ("Bull", 10.0)]):
    f = [cf + (m - BASE_MARGIN) * DELTA_FCF for cf in x["fcf"]]
    v = dcf_value(f, wacc, g, x["net_debt"], x["minorities"], x["shares"])
    col.metric(f"{name} ({m} USD/bbl)", f"{v:.2f} €")