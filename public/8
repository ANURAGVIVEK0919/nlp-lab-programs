# Q8: Bigram Frequency in 3 Documents
import nltk
from nltk import word_tokenize
from nltk.util import ngrams
from nltk.corpus import stopwords
from collections import Counter

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

doc1 = "Convolutional Neural Networks are similar to Neural Networks"
doc2 = "Convolutional Neural Networks use images"
doc3 = "Neural Networks have neurons arranged in dimensions"

documents = doc1 + " " + doc2 + " " + doc3
tokens = word_tokenize(documents.lower())

stop_words = set(stopwords.words("english"))
filtered = [
    word for word in tokens
    if word.isalpha() and word not in stop_words
]

bigrams = list(ngrams(filtered, 2))
frequency = Counter(bigrams)

print("Unique Bigrams:", len(frequency))
print("Top 5 Bigrams:")
for bigram, count in frequency.most_common(5):
    print(bigram, "->", count)
