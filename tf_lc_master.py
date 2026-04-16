import csv
import random

num_records = 1000

currencies = ["USD", "GBP", "INR"]
statuses = ["OPEN", "CLOSED", "AMENDED", "UTILIZED"]

with open("tf_lc_master.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["lc_id", "customer_id", "amount", "currency", "status"])

    for i in range(num_records):

        lc_id = f"LC{1001 + i}"
        customer_id = random.randint(1, 1000)
        amount = random.randint(20000, 100000)
        currency = random.choice(currencies)
        status = random.choice(statuses)

        writer.writerow([
            lc_id,
            customer_id,
            amount,
            currency,
            status
        ])

print("1000 LC records generated successfully")