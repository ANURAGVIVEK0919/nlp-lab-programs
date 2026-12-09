# Q10: Top-Down and Bottom-Up Parsing
from nltk import CFG
from nltk.parse import RecursiveDescentParser, ShiftReduceParser

grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N
VP -> V NP
Det -> 'the' | 'a' | 'an'
N -> 'boy' | 'girl' | 'apple'
V -> 'eats' | 'likes'
""")

sentence = input("Enter sentence: ").lower().split()

print("\\nTOP-DOWN PARSING")
top_down = RecursiveDescentParser(grammar)
top_tree_found = False

for tree in top_down.parse(sentence):
    tree.pretty_print()
    top_tree_found = True
    break

if not top_tree_found:
    print("No parse found using Top-Down Parser.")

print("\\nBOTTOM-UP PARSING")
bottom_up = ShiftReduceParser(grammar)
bottom_tree_found = False

for tree in bottom_up.parse(sentence):
    tree.pretty_print()
    bottom_tree_found = True
    break

if not bottom_tree_found:
    print("No parse found using Bottom-Up Parser.")
