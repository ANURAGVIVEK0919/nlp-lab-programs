# Q2: Morphological Analysis Using Stemming and Lemmatization
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download("wordnet")

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

word = input("Enter a word: ").lower()
print("Stem:", stemmer.stem(word))
print("Lemma:", lemmatizer.lemmatize(word, pos="v"))

root = input("Enter root word: ").lower()
form = input("Enter form (past/ing): ").lower()

if form == "past":
    if root.endswith("e"):
        generated = root + "d"
    else:
        generated = root + "ed"
elif form == "ing":
    if root.endswith("e"):
        generated = root[:-1] + "ing"
    else:
        generated = root + "ing"
else:
    generated = "Invalid form"

print("Generated word:", generated)
