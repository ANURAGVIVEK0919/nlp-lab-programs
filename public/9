# Q9: Bigram Language Model and Next-Word Prediction
from collections import Counter

corpus = [
    "I like red apples",
    "I like green tea",
    "I drink hot tea",
    "You drink cold water",
    "You like fresh apples"
]

bigrams = []
for sentence in corpus:
    words = sentence.lower().split()
    for index in range(len(words) - 1):
        bigrams.append((words[index], words[index + 1]))

counts = Counter(bigrams)

sentence = input("Enter a sentence: ").lower().split()

if sentence:
    last_word = sentence[-1]
    next_words = {}

    for (word1, word2), count in counts.items():
        if word1 == last_word:
            next_words[word2] = count

    if next_words:
        predictions = Counter(next_words).most_common(5)
        print("Predicted next word:", predictions[0][0])
        print("Completed sentence:", " ".join(sentence + [predictions[0][0]]))
        print("Top predictions:", predictions)
    else:
        print("No prediction available")
else:
    print("Please enter a sentence")
