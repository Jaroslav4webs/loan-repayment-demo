"""Show how a loan balance changes after three payment attempts."""

from decimal import Decimal

from loan import Loan


def main() -> None:
    loan = Loan(Decimal("1000.00"))
    print(f"Opening balance: {loan.balance} ({loan.status})")

    for payment in (Decimal("250.00"), Decimal("750.01"), Decimal("750.00")):
        try:
            loan.apply_payment(payment)
        except ValueError as error:
            outcome = f"Rejected {payment}: {error}"
        else:
            outcome = f"Paid {payment}."
        print(f"{outcome} Balance: {loan.balance} ({loan.status})")


if __name__ == "__main__":
    main()
