import pandas as pd

df = pd.read_csv("output/validated_transactions.csv")

accounts = pd.read_csv("data/accounts.csv")

df["net_amount"] = df.apply(
    lambda x: x["amount"] if x["txn_type"] == "CREDIT"
    else -x["amount"],
    axis=1
)

daily = df.groupby(
    ["account_id", "txn_date"]
)["net_amount"].sum().reset_index()

daily = daily.sort_values(["account_id", "txn_date"])

daily["daily_change"] = daily["net_amount"]

daily = daily.merge(
    accounts[["account_id", "opening_balance"]],
    on="account_id",
    how="left"
)

daily["closing_balance"] = (
    daily["opening_balance"]
    + daily.groupby("account_id")["daily_change"].cumsum()
)

daily.to_csv("output/daily_balances.csv", index=False)

print("Daily balances calculated successfully")