import pandas as pd

df = pd.read_csv("output/validated_transactions.csv")

df["average_amount"] = df.groupby("account_id")["amount"].transform("mean")

high_value = df["amount"] > 100000

spike = df["amount"] > df["average_amount"] * 2

anomalies = df[high_value | spike].copy()

anomalies["issue_type"] = "SUSPICIOUS_TRANSACTION"

anomalies.to_csv("output/anomaly_report.csv", index=False)

print("Suspicious spike detection completed successfully")