from pathlib import Path
from openpyxl import load_workbook

FILE = Path(__file__).resolve().parent.parent / "Excel" / "HelleniQ_DCF.xlsx"


def load_inputs():
    wb = load_workbook(FILE, data_only=True)
    dcf = wb["DCF"]
    fcf = [dcf.cell(row=5, column=col).value for col in range(3, 9)]  # C5:H5
    return {
        "fcf": fcf,
        "wacc": dcf["B15"].value,
        "g": dcf["B12"].value,
        "net_debt": dcf["B24"].value,
        "minorities": dcf["B25"].value,
        "shares": dcf["B27"].value,
        "price": dcf["B29"].value,
        "excel_value": dcf["B28"].value,
    }


def dcf_value(fcf, wacc, g, net_debt, minorities, shares):
    pv_fcf = sum(cf / (1 + wacc) ** n for n, cf in enumerate(fcf, start=1))
    tv = fcf[-1] * (1 + g) / (wacc - g)
    pv_tv = tv / (1 + wacc) ** len(fcf)
    ev = pv_fcf + pv_tv
    equity = ev - net_debt - minorities
    return equity / shares


if __name__ == "__main__":
    x = load_inputs()
    value = dcf_value(x["fcf"], x["wacc"], x["g"],
                      x["net_debt"], x["minorities"], x["shares"])
    print(f"Python value per share: {value:.4f}")
    print(f"Excel value per share:  {x['excel_value']:.4f}")
    print(f"Difference:             {value - x['excel_value']:.8f}")