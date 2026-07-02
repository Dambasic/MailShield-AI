import pandas as pd

df = pd.read_csv(
    "data/spam.csv",
    sep="\t",
    names=["label", "message"]
)

print(df.head())
print(df.shape)

print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)