# Take-Home Task: Payments Reconciliation Pipeline

**Time budget:** 8 hours  
**Deliverable:** A git repository (GitHub/GitLab). Send us the link when done.

---

## Background

You're joining a small payments company. Every day, the finance team manually reconciles transactions, refunds, and chargebacks to check if the books balance. Right now it's done by hand in Excel — slow, error-prone, and doesn't scale.

Your job is to automate it.

---

## What You're Given

Three CSV files:

- `transactions.csv` (~1M rows in production, sample provided)
- `refunds.csv` (~50K rows in production, sample provided)
- `chargebacks.csv` (~5K rows in production, sample provided)

Open the files and explore them — the columns should be self-explanatory.

---

## What We Need

Build a Python pipeline that produces:

1. **A per-merchant daily revenue report** — for each merchant, for each day, what did they actually make after refunds and chargebacks?

2. **A list of suspicious transactions** — specifically, any transaction where the total amount refunded exceeds what the customer originally paid.

The exact output format is up to you. Use your judgment.

---

## Requirements

- Python 3.9+
- No proprietary libraries
- Your README must explain:
  - How to install and run the pipeline
  - Any assumptions you made and why
  - How you'd handle this at the full production scale

---

## Submission

Push your code to a GitHub or GitLab repo and send us the link. Include sample outputs generated from the provided data.
