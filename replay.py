import pandas as pd
import os
import sys

source = "data/transactions.csv"
output = "output/replayed_transactions.csv"
temp = output + ".tmp"

os.makedirs("output", exist_ok=True)

df = pd.read_csv(source)

df = df.drop_duplicates(subset=["transaction_id"])

df.to_csv(temp, index=False)

if "--fail" in sys.argv:
    print("Simulated batch failure!")
    sys.exit(1)

os.replace(temp, output)

print("Batch replay completed safely")