import csv
import random

num_records = 1000

charge_types = [
    "PROCESSING",
    "ADVISING",
    "CONFIRMATION",
    "AMENDMENT",
    "NEGOTIATION",
    "DOCUMENT_CHECK"
]

with open("tf_lc_charges.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["charge_id", "lc_id", "charge_type", "amount"])

    for i in range(num_records):

        charge_id = f"C{1001 + i}"
        lc_id = f"LC{1000 + random.randint(1,500)}"
        charge_type = random.choice(charge_types)
        amount = random.randint(100, 1000)

        writer.writerow([
            charge_id,
            lc_id,
            charge_type,
            amount
        ])

print("1000 LC charge records generated successfully")