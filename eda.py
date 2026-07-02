import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load cleaned dataset
df = pd.read_csv("data/cleaned_spam.csv")

print("=" * 60)
print("Dataset Information")
print("=" * 60)

print(df.head())

print("\nShape:", df.shape)

print("\nClass Distribution:")
print(df["label"].value_counts())

# -----------------------------
# Feature Engineering
# -----------------------------

df["num_characters"] = df["message"].apply(len)

df["num_words"] = df["message"].apply(lambda x: len(x.split()))

df["num_sentences"] = df["message"].apply(lambda x: len(x.split(".")))

print("\nStatistical Summary")
print(df.describe())

# -----------------------------
# Spam vs Ham Count
# -----------------------------

plt.figure(figsize=(5,5))

df["label"].value_counts().plot(
    kind="bar",
    color=["skyblue","salmon"]
)

plt.xticks([0,1],["Ham","Spam"])

plt.title("Spam vs Ham")

plt.xlabel("Category")

plt.ylabel("Count")

plt.show()

# -----------------------------
# Histogram
# -----------------------------

plt.figure(figsize=(8,5))

plt.hist(
    df[df["label"]==0]["num_characters"],
    bins=50,
    alpha=0.7,
    label="Ham"
)

plt.hist(
    df[df["label"]==1]["num_characters"],
    bins=50,
    alpha=0.7,
    label="Spam"
)

plt.legend()

plt.title("Character Count Distribution")

plt.xlabel("Characters")

plt.ylabel("Frequency")

plt.show()

# -----------------------------
# Word Clouds
# -----------------------------

spam_words = " ".join(df[df["label"]==1]["message"])

ham_words = " ".join(df[df["label"]==0]["message"])

spam_cloud = WordCloud(
    width=800,
    height=400,
    background_color="white"
).generate(spam_words)

plt.figure(figsize=(12,6))

plt.imshow(spam_cloud)

plt.axis("off")

plt.title("Spam Word Cloud")

plt.show()

ham_cloud = WordCloud(
    width=800,
    height=400,
    background_color="white"
).generate(ham_words)

plt.figure(figsize=(12,6))

plt.imshow(ham_cloud)

plt.axis("off")

plt.title("Ham Word Cloud")

plt.show()