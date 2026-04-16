import csv
import random
from datetime import datetime, timedelta

num_records = 1000
start_date = datetime(2025, 1, 1)

with open("tf_payment.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["payment_id", "lc_id", "amount", "payment_date"])

    for i in range(num_records):

        payment_id = f"P{1001 + i}"
        lc_id = f"LC{1000 + random.randint(1,500)}"
        amount = random.randint(5000, 50000)

        random_days = random.randint(0, 365)
        payment_date = start_date + timedelta(days=random_days)

        writer.writerow([
            payment_id,
            lc_id,
            amount,
            payment_date.strftime("%Y-%m-%d")
        ])

print("1000 payment records generated successfully")