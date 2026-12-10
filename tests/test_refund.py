import pytest

from payments.payment import Payment
from payments.refund import RefundService


def test_successful_refund():

    payment = Payment(101, 1000)

    service = RefundService()

    result = service.process_refund(payment, 500)

    assert result["refund_amount"] == 500
    assert result["status"] == "REFUND_SUCCESS"


def test_refund_exceeds_payment():

    payment = Payment(102, 1000)

    service = RefundService()

    with pytest.raises(ValueError):
        service.process_refund(payment, 1500)


def test_negative_refund():

    payment = Payment(103, 1000)

    service = RefundService()

    with pytest.raises(ValueError):
        service.process_refund(payment, -100)
        
def test_invalid_refund_amount():

    payment = Payment(104, 1000)

    service = RefundService()

    with pytest.raises(ValueError):
        service.process_refund(payment, "500")        