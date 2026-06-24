import pandas as pd


def load_data():
    transactions = pd.read_csv("transactions.csv")
    refunds = pd.read_csv("refunds.csv")
    chargebacks = pd.read_csv("chargebacks.csv")

    return transactions, refunds, chargebacks