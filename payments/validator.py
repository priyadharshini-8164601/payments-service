class RefundValidator:

    def validate(self, payment, refund_amount):

        if payment is None:
            raise ValueError("Payment not found")

        if payment.status != "SUCCESS":
            raise ValueError("Only successful payments can be refunded")

        if refund_amount <= 0:
            raise ValueError("Refund amount must be greater than zero")

        if refund_amount > payment.amount:
            raise ValueError("Refund amount exceeds payment amount")

        return True