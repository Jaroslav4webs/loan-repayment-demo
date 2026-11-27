# Loan Repayment Demo

This Python example isolates the repayment rule from my Loan Management System. A payment reduces the outstanding balance. If it would take the balance below zero, the model rejects it. Paying off the exact balance closes the loan.

| Payment attempt | Result | Remaining balance | Loan status |
| --- | --- | ---: | --- |
| Opening balance | Loan opened | 1000.00 | ACTIVE |
| Pay 250.00 | Accepted | 750.00 | ACTIVE |
| Pay 750.01 | Rejected | 750.00 | ACTIVE |
| Pay 750.00 | Accepted | 0.00 | CLOSED |

## Run the example

From the project folder, use Python 3.9 or later. The demo uses only the standard library.

```sh
python3 demo.py
```

## Run the tests

```sh
python3 -m unittest -v
```

The [loan model](loan.py) uses `Decimal` for money and accepts positive amounts in whole cents. It checks each payment before changing the balance. The [unit tests](test_loan.py) cover partial payments, overpayments, full repayment and invalid amounts.
