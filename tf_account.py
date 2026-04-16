import csv
import random

rows = 1000
account_types = ["CURRENT", "SAVINGS"]

with open("tf_account.csv", "w", newline="") as f:
    writer = csv.writer(f)
    
    # header
    writer.writerow(["account_id","customer_id","account_type","balance"])
    
    for i in range(1, rows + 1):
        account_id = f"A{i:04d}"
        customer_id = random.randint(1,300)
        account_type = random.choice(account_types)
        balance = random.randint(5000,500000)

        writer.writerow([account_id, customer_id, account_type, balance])

print("1000 rows generated in tf_account_1000.csv")
