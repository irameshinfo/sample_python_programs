import csv
import random

rows = 1000

countries = [
    ("US","United States"),
    ("UK","United Kingdom"),
    ("IN","India"),
    ("SG","Singapore"),
    ("AE","UAE"),
    ("DE","Germany"),
    ("FR","France"),
    ("JP","Japan"),
    ("CN","China"),
    ("AU","Australia")
]

with open("tf_country.csv","w",newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["country_code","country_name"])

    for i in range(rows):
        code,name = random.choice(countries)
        writer.writerow([code,name])

print("1000 rows generated in tf_country_1000.csv")