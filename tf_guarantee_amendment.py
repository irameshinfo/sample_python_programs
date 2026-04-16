import csv
import random
from datetime import datetime, timedelta

num_records = 1000

start_date = datetime(2025, 1, 1)

with open("tf_guarantee_amendment.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["amendment_id", "guarantee_id", "amendment_date", "amount_change"])

    for i in range(1, num_records + 1):

        amendment_id = f"GA{i}"
        guarantee_id = f"G{1000 + random.randint(1,500)}"

        random_days = random.randint(0, 365)
        amendment_date = start_date + timedelta(days=random_days)

        amount_change = random.randint(-10000, 20000)

        writer.writerow([
            amendment_id,
            guarantee_id,
            amendment_date.strftime("%Y-%m-%d"),
            amount_change
        ])

print("1000 amendment records generated successfully")