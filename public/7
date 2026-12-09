# Q7: MLE, Laplace, Add-k, and Good-Turing Smoothing
from collections import Counter

counts = {
    "apple": 5, "banana": 4, "orange": 3,
    "grape": 2, "mango": 2, "pear": 1,
    "kiwi": 1, "guava": 1, "peach": 1,
    "plum": 1, "cherry": 0, "papaya": 0
}

N = sum(counts.values())
V = len(counts)
k = 0.5

# Frequency of frequency values
Nc = Counter(counts.values())
gt = {}

for word, count in counts.items():
    if Nc[count] > 0 and Nc[count + 1] > 0:
        gt[word] = (count + 1) * Nc[count + 1] / Nc[count]
    else:
        gt[word] = count

total_gt = sum(gt.values())

print("Word    MLE    Laplace   Add-k   Good-Turing")
for word, count in counts.items():
    mle = count / N
    laplace = (count + 1) / (N + V)
    add_k = (count + k) / (N + k * V)
    good_turing = gt[word] / total_gt if total_gt else 0

    print(
        word,
        round(mle, 3),
        round(laplace, 3),
        round(add_k, 3),
        round(good_turing, 3)
    )
