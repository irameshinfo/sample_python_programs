import csv
import random
from datetime import datetime, timedelta

num_records = 1000
start_date = datetime(2025, 1, 1)

statuses = ["OPEN", "AMENDED", "UTILIZED", "CLOSED"]

with open("lc_status.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["status_id", "lc_id", "status_date", "status"])

    for i in range(num_records):

        status_id = f"S{1001 + i}"
        lc_id = f"LC{1000 + random.randint(1,500)}"
        status = random.choice(statuses)

        random_days = random.randint(0, 365)
        status_date = start_date + timedelta(days=random_days)

        writer.writerow([
            status_id,
            lc_id,
            status_date.strftime("%Y-%m-%d"),
            status
        ])

print("1000 LC status records generated successfully")