# Project 3 - Restaurant / Food Delivery Insights
**Tools:** SQL (MySQL) + Excel | **Dataset:** Zomato Restaurants (Kaggle)

## Problem statement
Which cuisines and price ranges perform best in each city?

## Steps
1. `data/zomato.csv` is a SAMPLE file. For real results download the Zomato dataset from Kaggle and map its columns in `schema.sql`.
2. MySQL: run `schema.sql` (create DB/table), import the CSV with Table Data Import Wizard, then run the cleaning statements.
3. Run each query in `queries.sql`, export results to Excel (Result Grid -> Export).
4. No MySQL? Run `python run_queries.py` - it runs the same queries in SQLite and writes `outputs/restaurant_report.xlsx` with charts.
