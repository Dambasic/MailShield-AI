import nltk

print("Downloading NLTK resources...")

nltk.download("punkt")
nltk.download("punkt_tab")   # Required for newer NLTK versions
nltk.download("stopwords")

print("Done!")