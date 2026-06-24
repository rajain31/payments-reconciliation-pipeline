import pandas as pd


def find_suspicious_transactions(transactions, refunds):

    # Add all refunds per transaction
    refund_summary = (
        refunds
        .groupby("transaction_id")["refund_amount"]
        .sum()
        .reset_index()
    )

    refund_summary.rename(
        columns={
            "refund_amount": "total_refunded"
        },
        inplace=True
    )


    # Join refunds with original transactions
    suspicious = transactions.merge(
        refund_summary,
        on="transaction_id",
        how="inner"
    )


    # Find where refund > original payment
    suspicious = suspicious[
        suspicious["total_refunded"]
        >
        suspicious["amount"]
    ]


    # Select useful columns
    suspicious = suspicious[
        [
            "transaction_id",
            "merchant_id",
            "amount",
            "total_refunded",
            "date"
        ]
    ]


    return suspicious