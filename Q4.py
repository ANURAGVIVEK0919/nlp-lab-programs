# Q4: Minimum Edit Distance
def edit_distance(source, target):
    m, n = len(source), len(target)

    # Create matrix
    distance = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        distance[i][0] = i
    for j in range(n + 1):
        distance[0][j] = j

    # Fill matrix
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if source[i - 1] == target[j - 1] else 1
            distance[i][j] = min(
                distance[i - 1][j] + 1,       # deletion
                distance[i][j - 1] + 1,       # insertion
                distance[i - 1][j - 1] + cost # substitution
            )

    # Print matrix
    print("\\nEdit Distance Matrix:")
    for row in distance:
        print(row)

    # Find operations
    i, j = m, n
    operations = []

    while i > 0 or j > 0:
        if i > 0 and j > 0 and source[i - 1] == target[j - 1]:
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and distance[i][j] == distance[i - 1][j - 1] + 1:
            operations.append(f"Substitute '{source[i - 1]}' with '{target[j - 1]}'")
            i -= 1
            j -= 1
        elif j > 0 and distance[i][j] == distance[i][j - 1] + 1:
            operations.append(f"Insert '{target[j - 1]}'")
            j -= 1
        else:
            operations.append(f"Delete '{source[i - 1]}'")
            i -= 1

    print("\\nOperations (in transformation order):")
    for operation in reversed(operations):
        print(operation)

    print("Minimum Edit Distance:", distance[m][n])


wrong_word = input("Enter wrong word: ")
correct_word = input("Enter correct word: ")
edit_distance(wrong_word, correct_word)
