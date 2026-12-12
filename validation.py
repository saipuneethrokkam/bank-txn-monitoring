import pandas as pd

transactions = pd.read_csv("output/deduplicated_transactions.csv")

accounts = pd.read_csv("data/accounts.csv")

valid_accounts = accounts[
    accounts["account_status"] == "ACTIVE"
]["account_id"]

valid_transactions = transactions[
    transactions["account_id"].isin(valid_accounts)
]

invalid_transactions = transactions[
    ~transactions["account_id"].isin(valid_accounts)
]

valid_transactions.to_csv(
    "output/validated_transactions.csv",
    index=False
)

invalid_transactions.to_csv(
    "output/invalid_accounts.csv",
    index=False
)

print("Validation completed successfully")