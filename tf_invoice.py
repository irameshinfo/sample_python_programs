import csv
import random
from datetime import datetime, timedelta

num_records = 1000
start_date = datetime(2025, 1, 1)

with open("tf_invoice.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["invoice_id", "lc_id", "invoice_amount", "invoice_date"])

    for i in range(num_records):

        invoice_id = f"I{1001 + i}"
        lc_id = f"LC{1001 + random.randint(0, 500)}"
        invoice_amount = random.randint(10000, 50000)

        random_days = random.randint(0, 365)
        invoice_date = start_date + timedelta(days=random_days)

        writer.writerow([
            invoice_id,
            lc_id,
            invoice_amount,
            invoice_date.strftime("%Y-%m-%d")
        ])

print("1000 invoice records generated successfully")