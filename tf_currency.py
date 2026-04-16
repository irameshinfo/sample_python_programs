import csv

# Currency list
currencies = [
    ("USD", "US Dollar"),
    ("GBP", "British Pound"),
    ("INR", "Indian Rupee"),
    ("EUR", "Euro"),
    ("JPY", "Japanese Yen"),
    ("AUD", "Australian Dollar"),
    ("CAD", "Canadian Dollar"),
    ("CHF", "Swiss Franc"),
    ("CNY", "Chinese Yuan"),
    ("SGD", "Singapore Dollar"),
    ("AED", "UAE Dirham"),
    ("SAR", "Saudi Riyal")
]

# Write to CSV
with open("tf_currency.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["currency_code", "currency_name"])
    writer.writerows(currencies)

print("Currency file generated successfully")