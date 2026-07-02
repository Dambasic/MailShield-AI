import string
import nltk

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from nltk.tokenize import word_tokenize

ps = PorterStemmer()

def transform_text(text):

    # Convert to lowercase
    text = text.lower()

    # Tokenize
    words = word_tokenize(text)

    cleaned_words = []

    for word in words:

        if word.isalnum():
            cleaned_words.append(word)

    filtered_words = []

    for word in cleaned_words:

        if word not in stopwords.words("english"):

            filtered_words.append(word)

    stemmed_words = []

    for word in filtered_words:

        stemmed_words.append(ps.stem(word))

    return " ".join(stemmed_words)