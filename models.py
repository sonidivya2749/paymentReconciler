class Sale:
    def __init__(self, sale_id, txn_id, amount, time):
        self.sale_id = sale_id
        self.txn_id = txn_id
        self.amount = amount
        self.time = time


class Payment:
    def __init__(self, txn_id, amount, time):
        self.txn_id = txn_id 
        self.amount = amount
        self.time = time 
