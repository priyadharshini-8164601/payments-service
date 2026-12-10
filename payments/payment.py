class Payment:

    def __init__(self, payment_id, amount, status="COMPLETED"):
        self.payment_id = payment_id
        self.amount = amount
        self.status = status

    def get_payment_details(self):
        return {
            "payment_id": self.payment_id,
            "amount": self.amount,
            "status": self.status
        }