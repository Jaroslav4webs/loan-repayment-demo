"""Repayment rules for a single loan balance."""

from decimal import Decimal, InvalidOperation


CENT = Decimal("0.01")


def _positive_money(value: Decimal) -> Decimal:
    if not isinstance(value, Decimal) or not value.is_finite() or value <= 0:
        raise ValueError("Amounts must be positive, finite Decimal values.")
    try:
        money = value.quantize(CENT)
    except InvalidOperation as error:
        raise ValueError("The amount exceeds the supported precision.") from error
    if money != value:
        raise ValueError("Amounts must be in whole cents.")
    return money


class Loan:
    def __init__(self, opening_balance: Decimal) -> None:
        self._balance = _positive_money(opening_balance)

    @property
    def balance(self) -> Decimal:
        return self._balance

    @property
    def status(self) -> str:
        return "CLOSED" if self._balance == 0 else "ACTIVE"

    def apply_payment(self, amount: Decimal) -> None:
        payment = _positive_money(amount)
        if self.status == "CLOSED":
            raise ValueError("The loan is already closed.")
        if payment > self._balance:
            raise ValueError("The payment cannot exceed the outstanding balance.")
        self._balance -= payment
