import csv
import random
from datetime import datetime, timedelta

num_records = 1000
start_date = datetime(2025, 1, 1)

with open("tf_guarantee_claim.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["claim_id", "guarantee_id", "claim_date", "amount"])

    for i in range(num_records):

        claim_id = f"CL{1001 + i}"
        guarantee_id = f"G{1000 + random.randint(1,500)}"

        random_days = random.randint(0, 365)
        claim_date = start_date + timedelta(days=random_days)

        amount = random.randint(5000, 50000)

        writer.writerow([
            claim_id,
            guarantee_id,
            claim_date.strftime("%Y-%m-%d"),
            amount
        ])

print("1000 claim records generated successfully")