import pandas as pd

df = pd.read_csv("output/validated_transactions.csv")

df.to_csv(
    "output/curated_transactions.csv",
    index=False
)

print("Curated transaction table created successfully")