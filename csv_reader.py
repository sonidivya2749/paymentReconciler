import csv
from models  import Sale, Payment

def read_sales(filepath):
        sales= []
        with open(filepath, "r") as f:
           data = csv.DictReader(f)
           for row in data:
             sales.append(Sale(row["sale_id"], row["txn_id"], row["amount"], row["time"]))  
        return sales   


def read_payments(filepath):
        payments = []
        with open(filepath, "r") as f:
           data = csv.DictReader(f)
           for row in data:
             payments.append(Payment(row["txn_id"], row["amount"], row["time"]))

        return payments




