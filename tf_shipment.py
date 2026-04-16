import csv
import random
from datetime import datetime, timedelta

num_records = 1000
start_date = datetime(2025, 1, 1)

ports = ["NY", "LONDON", "MUMBAI", "SINGAPORE", "DUBAI", "HAMBURG"]

with open("tf_shipment.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["shipment_id", "lc_id", "shipment_date", "port"])

    for i in range(1, num_records + 1):

        shipment_id = f"SHP{i}"
        lc_id = f"LC{1000 + random.randint(1,500)}"

        random_days = random.randint(0, 365)
        shipment_date = start_date + timedelta(days=random_days)

        port = random.choice(ports)

        writer.writerow([
            shipment_id,
            lc_id,
            shipment_date.strftime("%Y-%m-%d"),
            port
        ])

print("1000 shipment records generated successfully")