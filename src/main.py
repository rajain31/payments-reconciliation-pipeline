from load_data import load_data
from revenue_report import create_revenue_report
from suspicious_transactions import find_suspicious_transactions


transactions, refunds, chargebacks = load_data()


report = create_revenue_report(
    transactions,
    refunds,
    chargebacks
)


print(report)


report.to_csv(
    "output/daily_revenue_report.csv",
    index=False
)


print("Revenue report created successfully")


suspicious = find_suspicious_transactions(
    transactions,
    refunds
)


print("\nSuspicious Transactions:")
print(suspicious)


suspicious.to_csv(
    "output/suspicious_transactions.csv",
    index=False
)


print("Suspicious transaction report created successfully")