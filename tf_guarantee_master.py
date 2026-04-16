import csv
import random

num_records = 1000

currencies = ["USD", "GBP", "INR"]

with open("tf_guarantee_master.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["guarantee_id", "customer_id", "amount", "currency"])

    for i in range(num_records):

        guarantee_id = f"G{1001 + i}"
        customer_id = random.randint(1, 1000)
        amount = random.randint(10000, 100000)
        currency = random.choice(currencies)

        writer.writerow([
            guarantee_id,
            customer_id,
            amount,
            currency
        ])

print("1000 guarantee records generated successfully")