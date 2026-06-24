import pandas as pd

def create_revenue_report(transactions, refunds, chargebacks):

    # Transaction daily revenue
    transaction_daily = (
        transactions
        .groupby(["merchant_id", "date"])["amount"]
        .sum()
        .reset_index()
    )

    transaction_daily.rename(
        columns={
            "amount": "total_transactions"
        },
        inplace=True
    )

    # Attach original transaction date to refunds
    refunds = refunds.merge(
        transactions[
            [
                "transaction_id",
                "date"
            ]
        ],
        on="transaction_id",
        how="left",
        suffixes=("", "_transaction")
    )


    refund_daily = (
        refunds
        .groupby(
            [
                "merchant_id",
                "date_transaction"
            ]
        )["refund_amount"]
        .sum()
        .reset_index()
    )


    refund_daily.rename(
        columns={
            "date_transaction": "date",
            "refund_amount": "total_refunds"
        },
        inplace=True
    )

    # Attach original transaction date to chargebacks
    chargebacks = chargebacks.merge(
        transactions[
            [
                "transaction_id",
                "date"
            ]
        ],
        on="transaction_id",
        how="left",
        suffixes=("", "_transaction")
    )


    chargeback_daily = (
        chargebacks
        .groupby(
            [
                "merchant_id",
                "date_transaction"
            ]
        )["chargeback_amount"]
        .sum()
        .reset_index()
    )


    chargeback_daily.rename(
        columns={
            "date_transaction": "date",
            "chargeback_amount": "total_chargebacks"
        },
        inplace=True
    )

    # Combine all amounts
    report = transaction_daily.merge(
        refund_daily,
        on=[
            "merchant_id",
            "date"
        ],
        how="left"
    )


    report = report.merge(
        chargeback_daily,
        on=[
            "merchant_id",
            "date"
        ],
        how="left"
    )


    # Missing refunds/chargebacks become zero
    report = report.fillna(0)

    # Final revenue calculation
    report["net_revenue"] = (
        report["total_transactions"]
        -
        report["total_refunds"]
        -
        report["total_chargebacks"]
    )


    return report