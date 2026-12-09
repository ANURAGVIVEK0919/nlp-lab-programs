# Q3: Graph of Word Frequency
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import matplotlib.pyplot as plt
from collections import Counter

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

text = """
Natural Language Processing is a part of Artificial Intelligence.
It deals with the interaction between computers and humans
using natural language.
"""

# Tokenization
tokens = word_tokenize(text.lower())

# Remove stopwords
stop_words = set(stopwords.words("english"))
filtered = []
for word in tokens:
    if word.isalpha() and word not in stop_words:
        filtered.append(word)

# Count frequency
freq = Counter(filtered)
common = freq.most_common(5)

words = []
counts = []
for word, count in common:
    words.append(word)
    counts.append(count)

print(words)
print(counts)

# Plot graph
plt.bar(words, counts)
plt.title("Most Frequent Words")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.show()
