class Reconciler:
    def __init__(self,sales, payments):
        
        self.matched = []
        self.amount_mismatched =[]
        self.missing_payment =[]
        self.unmatched_payments = []
        self.duplicate = []
        self.rejected = []

        self.sales = sales
        self.payments = payments


    def reconcile(self):

        for i in self.sales:
            if float(i.amount) < 0 :
                self.rejected.append(i)


        seen = {}
        for i in self.payments:
            key = (i.txn_id, i.amount, i.time)
            if key in seen:
                self.duplicate.append(i)
            else:
                seen[key] = i
        
    

        for i in self.sales:
            if i in self.rejected:
                continue
            found = False
            has_mismatched = False
            for j in self.payments:
                if i.txn_id == j.txn_id:
                    found = True
                    if float(i.amount) != float(j.amount):
                       has_mismatched = True
            if found and has_mismatched:
                self.amount_mismatched.append(i)
            elif found:
                self.matched.append(i)


        for i in self.sales:
            if i in self.rejected:
                continue
            found = False
            for j in self.payments:
                if i.txn_id == j.txn_id:
                    found = True
            if found == False:
                self.missing_payment.append(i)


        for i in self.payments:
            
            found = False
            for j in self.sales:
                if j in self.rejected:
                    continue
                if i.txn_id == j.txn_id:
                    found = True
            if found == False:
                self.unmatched_payments.append(i)


       






        
                        