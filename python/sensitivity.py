import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from dcf_model import load_inputs, dcf_value

x = load_inputs()

# --- 1. Πίνακας WACC x g ---
waccs = [0.05, 0.0607, 0.07, 0.08, 0.09, 0.10]
gs = [0.01, 0.015, 0.02, 0.025, 0.03]

table = pd.DataFrame(
    {
        f"{g:.1%}": [
            dcf_value(x["fcf"], w, g, x["net_debt"], x["minorities"], x["shares"])
            for w in waccs
        ]
        for g in gs
    },
    index=[f"{w:.2%}" for w in waccs],
)
table.index.name = "WACC \\ g"
print(table.round(2))

os.makedirs("Data", exist_ok=True)
table.to_csv("Data/sensitivity_wacc_g.csv")

# --- 2. Γράφημα: αξία ανά μετοχή ως προς το WACC ---
os.makedirs("Charts", exist_ok=True)
grid = np.arange(0.05, 0.1001, 0.001)

fig, ax = plt.subplots(figsize=(9, 5))
for g in [0.01, 0.02, 0.03]:
    values = [
        dcf_value(x["fcf"], w, g, x["net_debt"], x["minorities"], x["shares"])
        for w in grid
    ]
    ax.plot(grid * 100, values, label=f"g = {g:.0%}")

ax.axhline(x["price"], color="red", linestyle="--",
           label=f"Market price {x['price']:.2f} €")
ax.axvline(x["wacc"] * 100, color="gray", linestyle=":",
           label=f"Our WACC {x['wacc']:.2%}")
ax.set_xlabel("WACC (%)")
ax.set_ylabel("Value per share (€)")
ax.set_title("HELLENiQ ENERGY: DCF value per share vs WACC")
ax.legend()
ax.grid(alpha=0.3)
fig.savefig("Charts/value_vs_wacc.png", dpi=150, bbox_inches="tight")
print("Saved chart")