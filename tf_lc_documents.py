import csv
import random
from datetime import datetime, timedelta

num_records = 1000
start_date = datetime(2025, 1, 1)

document_types = [
    "INVOICE",
    "BILL_OF_LADING",
    "PACKING_LIST",
    "CERTIFICATE_OF_ORIGIN",
    "INSURANCE_DOCUMENT"
]

with open("tf_lc_documents.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["doc_id", "lc_id", "document_type", "submitted_date"])

    for i in range(num_records):

        doc_id = f"D{1001 + i}"
        lc_id = f"LC{1000 + random.randint(1,500)}"
        document_type = random.choice(document_types)

        random_days = random.randint(0, 365)
        submitted_date = start_date + timedelta(days=random_days)

        writer.writerow([
            doc_id,
            lc_id,
            document_type,
            submitted_date.strftime("%Y-%m-%d")
        ])

print("1000 LC document records generated successfully")