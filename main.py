from csv_reader import read_sales, read_payments
from Reconciler import Reconciler

sales = read_sales("data/sales.csv")
payments = read_payments("data/payment.csv")

reconciler = Reconciler(sales, payments)
reconciler.reconcile()

def main():
    print("matched records: ",len(reconciler.matched), )
    print("missing payments:", len(reconciler.missing_payment ))
    print("duplicate records :",len(reconciler.duplicate))
    print("amount mismatched :", len(reconciler.amount_mismatched))
    print("payment rejected :",len(reconciler.rejected))
    print("unmatched payments :", len(reconciler.unmatched_payments))

    print("Missing payments:")
    for sale in reconciler.missing_payment[:5]:
        print(sale.sale_id)

    print("Unmatched payments:")
    for payment in reconciler.unmatched_payments[:5]:
        print(payment.txn_id)

    print("Duplicates:")
    for payment in reconciler.duplicate[:5]:
        print(payment.txn_id)

    print("Rejected sales:")
    for sale in reconciler.rejected[:5]:
        print(sale.sale_id)
 

if __name__ == "__main__":
    main()
