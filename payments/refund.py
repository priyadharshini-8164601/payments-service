from payments.validator import RefundValidator


class RefundService:

    def __init__(self):
        self.validator = RefundValidator()

    def process_refund(self, payment, refund_amount):

        self.validator.validate(payment, refund_amount)

        return {
            "payment_id": payment.payment_id,
            "refund_amount": refund_amount,
            "status": "REFUND_COMPLETED"
        }