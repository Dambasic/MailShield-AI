import pandas as pd

# Load the UCI SMS Spam Collection dataset (tab-separated)
df = pd.read_csv(
    "data/spam.csv",
    sep="\t",
    header=None,
    names=["label", "message"]
)

print("=" * 60)
print("Dataset Loaded Successfully")
print("=" * 60)

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Remove duplicate messages
df = df.drop_duplicates()

print("\nShape After Removing Duplicates:")
print(df.shape)

# Convert labels to numbers
df["label"] = df["label"].map({
    "ham": 0,
    "spam": 1
})

print("\nLabel Counts:")
print(df["label"].value_counts())

# Save cleaned dataset
df.to_csv("data/cleaned_spam.csv", index=False)

print("\n✅ Cleaned dataset saved as data/cleaned_spam.csv")