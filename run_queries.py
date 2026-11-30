"""Runs the same cleaning + queries.sql in SQLite (no MySQL needed) and exports an Excel report with charts."""
import sqlite3, re, pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

df = pd.read_csv("data/zomato.csv")
df = df.drop_duplicates(subset="restaurant_id").dropna(subset=["rating"])      # clean (= CLEAN 1 & 2 in schema.sql)
con = sqlite3.connect(":memory:"); df.to_sql("restaurants", con, index=False)
print("Rows after cleaning:", len(df))

sql = re.sub(r"--.*", "", open("queries.sql").read())
names = ["Top_Cities", "Rating_by_Cuisine", "Price_vs_Rating", "Best_Cuisine_per_City", "Online_Delivery"]
with pd.ExcelWriter("outputs/restaurant_report.xlsx") as w:
    for name, q in zip(names, [s.strip() for s in sql.split(";") if s.strip()]):
        res = pd.read_sql(q, con); res.to_excel(w, sheet_name=name, index=False)
        print(f"\n== {name} ==\n", res.head(8).to_string(index=False))

# Excel pivot-style charts
wb = load_workbook("outputs/restaurant_report.xlsx")
for sheet, col in [("Top_Cities", 2), ("Rating_by_Cuisine", 2), ("Price_vs_Rating", 2)]:
    ws = wb[sheet]; ch = BarChart(); ch.title = sheet.replace("_", " ")
    ch.add_data(Reference(ws, min_col=col, min_row=1, max_row=ws.max_row), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=ws.max_row)); ws.add_chart(ch, "F2")
wb.save("outputs/restaurant_report.xlsx")
