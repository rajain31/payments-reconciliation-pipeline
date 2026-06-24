# Payments Reconciliation Pipeline

## Overview

This project automates daily reconciliation of payment transactions, refunds, and chargebacks.

The pipeline generates:

1. A per-merchant daily revenue report.
2. A list of suspicious transactions where total refunded amount exceeds the original transaction amount.


## Project Structure

```
TestTask-StripeReconciliation

├── transactions.csv
├── refunds.csv
├── chargebacks.csv

├── src
│   ├── main.py
│   ├── load_data.py
│   ├── revenue_report.py
│   └── suspicious_transactions.py

├── output
│   ├── daily_revenue_report.csv
│   └── suspicious_transactions.csv

├── requirements.txt
└── README.md
```


## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```


## Running the Pipeline

Run:

```bash
python src/main.py
```


After execution, two files are generated:

```
output/daily_revenue_report.csv

output/suspicious_transactions.csv
```


## Output Explanation


### Daily Revenue Report

The report contains:

- merchant_id
- date
- total_transactions
- total_refunds
- total_chargebacks
- net_revenue


Revenue calculation:

```
Net Revenue =
Transaction Amount
-
Refund Amount
-
Chargeback Amount
```


Refunds and chargebacks are mapped back to the original transaction date to correctly represent the merchant's actual daily revenue.


### Suspicious Transactions

A transaction is considered suspicious when:

```
Total Refund Amount > Original Transaction Amount
```

The report contains:

- transaction_id
- merchant_id
- original amount
- total refunded amount
- transaction date


## Assumptions

1. All transactions, refunds, and chargebacks use the same currency.

2. Refunds and chargebacks contain valid transaction IDs.

3. A transaction can have multiple refunds, therefore refunds are aggregated before comparison.

4. Revenue is calculated after subtracting refunds and chargebacks from original transactions.

5. Suspicious transactions are identified only when total refunds exceed the original payment amount.


## Production Scale Considerations

The provided solution uses pandas and works well for the sample dataset.

For production scale (millions of transactions):

### Data Processing

- Process CSV files in chunks instead of loading everything into memory.
- Use distributed processing tools such as Spark if data volume increases significantly.


### Storage

Move data from CSV files into a database or data warehouse:

- PostgreSQL
- BigQuery
- Snowflake


### Performance Improvements

- Add indexes on transaction_id and merchant_id.
- Partition data by transaction date.
- Process reconciliation as daily batches.


### Reliability

Production systems should include:

- Data validation checks.
- Error logging.
- Monitoring.
- Automated scheduled jobs.