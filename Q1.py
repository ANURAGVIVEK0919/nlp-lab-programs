# Q1: Preprocess Customer Reviews
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk import pos_tag

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("averaged_perceptron_tagger_eng")

reviews = [
    "The product is amazing and works really well!",
    "I am not happy with the service. It was too slow.",
    "Excellent quality and fast delivery.",
    "The packaging was terrible and the product was damaged."
]

stop_words = set(stopwords.words("english"))

for review in reviews:
    print("\\nOriginal:", review)

    # Tokenization
    tokens = word_tokenize(review)
    print("Tokens:", tokens)

    # Stop-word removal
    filtered = []
    for word in tokens:
        if word.isalpha() and word.lower() not in stop_words:
            filtered.append(word.lower())
    print("Filtered:", filtered)

    # POS tagging
    print("POS Tags:", pos_tag(filtered))
