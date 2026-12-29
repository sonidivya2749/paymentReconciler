# Payment Reconciler

A command-line tool that compares a shop's sales register with its payment statement and reports what doesn't match.

## The problem

A sale recorded at the counter doesn't guarantee the money arrived. A payment can be missing, repeated or for the wrong amount. Checking thousands of rows by hand is slow and error-prone. This tool does that check.

## What it reports

| Result | Meaning |
|---|---|
| Matched | The sale has a payment with the same transaction ID and amount |
| Amount mismatch | The transaction ID matches, but the amount differs |
| Missing payment | A sale with no payment |
| Unmatched payment | A payment with no sale |
| Duplicate | A repeated payment record |
| Rejected | A sale with an invalid amount, such as a negative value |

## How it works

```mermaid
flowchart LR
    A[sales.csv] --> C[CSV reader]
    B[payment.csv] --> C
    C --> D[Sale and Payment objects]
    D --> E[Reconciler]
    E --> F[Report]
```

## Project structure

```
paymentReconciler/
├── main.py          # runs the program and prints the report
├── csv_reader.py    # turns CSV rows into objects
├── models.py        # Sale and Payment classes
├── Reconciler.py    # matching logic
└── data/
    ├── sales.csv
    └── payment.csv
```

## Input format

`data/sales.csv`

```csv
sale_id,txn_id,amount,time
S001,T1001,250.00,2026-12-01 10:05
```

`data/payment.csv`

```csv
txn_id,amount,time
T1001,250.00,2026-12-01 10:06
```

## Running it

You need Python 3. No third-party packages are required.

```bash
cd paymentReconciler
python main.py
```

The file paths are set in `main.py`.

## Test run

On generated data with 5,000 sales and 4,970 payments:

| Result | Count |
|---|---|
| Matched | 4500 |
| Amount mismatch | 200 |
| Missing payment | 200 |
| Rejected sales | 100 |
| Duplicate payments | 150 |
| Unmatched payments | 120 |

All six counts matched the problems planted in the data. The data is made up.

## Planned improvements

- Faster matching using a dictionary keyed by transaction ID
- Clear reasons for rejected rows, including non-numeric amounts
- Support for a second bank statement format
- Matching by amount and time when the transaction ID is missing
- Automated tests and a FastAPI upload endpoint