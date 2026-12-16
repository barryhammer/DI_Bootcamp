import csv
from pathlib import Path
import pandas as pd

src = Path(r"C:\Users\HP\Downloads\16_12_2026.xlsx")
dst = Path(r"C:\Users\HP\Downloads\16_12_2026_clean.csv")

if src.suffix.lower() in {".xlsx", ".xls"}:
    df = pd.read_excel(src)
else:
    for enc in ("utf-8-sig", "utf-8", "cp1255"):
        try:
            df = pd.read_csv(src, encoding=enc)
            break
        except UnicodeDecodeError:
            continue

df.to_csv(dst, index=False, encoding="utf-8-sig", quoting=csv.QUOTE_MINIMAL)