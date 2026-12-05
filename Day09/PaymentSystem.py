# An online store supports multiple payment methods: CreditCard, UPI, and NetBanking. Create a base class Payment with a method process_payment() and override it in each payment type.
class Payment:
    def process_payment(self, amount):
        raise NotImplementedError("Implement this in the payment subclass.")


class CreditCard(Payment):
    def process_payment(self, amount):
        print(f"Processing {amount:,} by credit card")


class UPI(Payment):
    def process_payment(self, amount):
        print(f"Processing {amount:,} by UPI")


class NetBanking(Payment):
    def process_payment(self, amount):
        print(f"Processing {amount:,} by net banking")


for payment in [CreditCard(), UPI(), NetBanking()]:
    payment.process_payment(1500)
