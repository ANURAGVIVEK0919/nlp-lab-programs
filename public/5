# Q5: POS Tagging and Parse Tree
import nltk
from nltk import word_tokenize, pos_tag, RegexpParser

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")

sentence = "The quick brown fox jumps over the lazy dog"

# Tokenization and POS tagging
tokens = word_tokenize(sentence)
tags = pos_tag(tokens)
print("POS Tags:", tags)

# Chunking grammar
grammar = "NP: {<DT>?<JJ>*<NN.*>+}"
parser = RegexpParser(grammar)

# Generate and display parse tree
tree = parser.parse(tags)
print("\\nParse Tree:")
tree.pretty_print()
