import unittest
from decimal import Decimal

from loan import Loan


class LoanRepaymentTests(unittest.TestCase):
    def setUp(self):
        self.loan = Loan(Decimal("1000.00"))

    def test_partial_payment_reduces_the_balance(self):
        self.loan.apply_payment(Decimal("250.00"))

        self.assertEqual(self.loan.balance, Decimal("750.00"))
        self.assertEqual(self.loan.status, "ACTIVE")

    def test_overpayment_leaves_the_remaining_balance_unchanged(self):
        self.loan.apply_payment(Decimal("250.00"))

        with self.assertRaisesRegex(ValueError, "cannot exceed"):
            self.loan.apply_payment(Decimal("750.01"))

        self.assertEqual(self.loan.balance, Decimal("750.00"))
        self.assertEqual(self.loan.status, "ACTIVE")

    def test_final_payment_closes_the_loan(self):
        self.loan.apply_payment(Decimal("250.00"))
        self.loan.apply_payment(Decimal("750.00"))

        self.assertEqual(self.loan.balance, Decimal("0.00"))
        self.assertEqual(self.loan.status, "CLOSED")

        with self.assertRaisesRegex(ValueError, "already closed"):
            self.loan.apply_payment(Decimal("0.01"))
        self.assertEqual(self.loan.balance, Decimal("0.00"))

    def test_invalid_amounts_leave_the_balance_unchanged(self):
        for amount in ("0.00", "-0.01", "0.001", "NaN", "Infinity"):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.loan.apply_payment(Decimal(amount))
                self.assertEqual(self.loan.balance, Decimal("1000.00"))


if __name__ == "__main__":
    unittest.main()
