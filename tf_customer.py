import csv
import random

# Sample company names
company_prefix = [
    "ABC", "Global", "Sunrise", "Prime", "Apex", "BlueSky", "NextGen",
    "SilverLine", "GreenField", "Pioneer", "Future", "Star", "Elite"
]

company_suffix = [
    "Corporation", "Industries", "Enterprises", "Exports", "Imports",
    "Trading", "Solutions", "Holdings", "Logistics", "Ltd", "Group"
]

countries = ["US", "UK", "IN"]

num_customers = 1000

with open("tf_customer.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["customer_id", "customer_name", "country"])

    for i in range(1, num_customers + 1):

        name = f"{random.choice(company_prefix)} {random.choice(company_suffix)}"
        country = random.choice(countries)

        writer.writerow([i, name, country])

print("1000 customers generated successfully")