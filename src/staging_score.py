"""Score fixture for the four staging deposit checks using synthetic data only."""
import csv
from pathlib import Path

with open('data/raw/orders.csv', newline='', encoding='utf-8') as file:
    customers = sorted({row['Customer_ID'] for row in csv.DictReader(file)
                        if row['Status'] == 'FULFILLED' and '2025-07-01' <= row['Order_Date'] < '2026-01-01'})
if Path('omit-one').exists():
    customers.pop()
with open('reports/scores.csv', 'w', newline='', encoding='utf-8') as file:
    out = csv.writer(file, lineterminator='\n')
    out.writerow(['Customer_ID','forecast_month','p_buy'])
    out.writerows((customer,'2026-01',0.123456) for customer in customers)
