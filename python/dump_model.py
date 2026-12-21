from openpyxl import load_workbook

wb = load_workbook(r"C:\Hellenic-energy-DCF\Excel\HelleniQ_DCF.xlsx", data_only=True)

with open(r"C:\Hellenic-energy-DCF\Data\model_dump.txt", "w", encoding="utf-8") as f:
    for name in ["DCF", "WACC", "Forecast"]:
        ws = wb[name]
        f.write(f"===== {name}\n")
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None:
                    f.write(f"{name} {c.coordinate} {c.value}\n")

print("Done")