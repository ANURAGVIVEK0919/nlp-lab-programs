# Q6: Rule-Based Machine Translation (English to Kannada)

# Bilingual lexicon
lexicon = {
    "boy": "ಹುಡುಗ", "girl": "ಹುಡುಗಿ",
    "apple": "ಸೇಬು", "apples": "ಸೇಬುಗಳು",
    "mango": "ಮಾವು", "water": "ನೀರು",
    "book": "ಪುಸ್ತಕ", "school": "ಶಾಲೆ",
    "dog": "ನಾಯಿ", "cat": "ಬೆಕ್ಕು",
    "red": "ಕೆಂಪು", "good": "ಒಳ್ಳೆಯ",
    "big": "ದೊಡ್ಡ", "small": "ಚಿಕ್ಕ",
    "beautiful": "ಸುಂದರ",
    "i": "ನಾನು", "you": "ನೀನು",
    "he": "ಅವನು", "she": "ಅವಳು",
    "they": "ಅವರು"
}

# Articles are removed during translation
articles = {"a", "an", "the"}

# Subject-verb agreement for supported subjects and verbs
verbs = {
    "eats": {
        "boy": "ತಿನ್ನುತ್ತಾನೆ", "girl": "ತಿನ್ನುತ್ತಾಳೆ",
        "i": "ತಿನ್ನುತ್ತೇನೆ", "you": "ತಿನ್ನುತ್ತೀಯೆ",
        "he": "ತಿನ್ನುತ್ತಾನೆ", "she": "ತಿನ್ನುತ್ತಾಳೆ",
        "they": "ತಿನ್ನುತ್ತಾರೆ"
    },
    "likes": {
        "boy": "ಇಷ್ಟಪಡುತ್ತಾನೆ", "girl": "ಇಷ್ಟಪಡುತ್ತಾಳೆ",
        "i": "ಇಷ್ಟಪಡುತ್ತೇನೆ", "you": "ಇಷ್ಟಪಡುತ್ತೀಯೆ",
        "he": "ಇಷ್ಟಪಡುತ್ತಾನೆ", "she": "ಇಷ್ಟಪಡುತ್ತಾಳೆ",
        "they": "ಇಷ್ಟಪಡುತ್ತಾರೆ"
    },
    "drinks": {
        "boy": "ಕುಡಿಯುತ್ತಾನೆ", "girl": "ಕುಡಿಯುತ್ತಾಳೆ",
        "i": "ಕುಡಿಯುತ್ತೇನೆ", "you": "ಕುಡಿಯುತ್ತೀಯೆ",
        "he": "ಕುಡಿಯುತ್ತಾನೆ", "she": "ಕುಡಿಯುತ್ತಾಳೆ",
        "they": "ಕುಡಿಯುತ್ತಾರೆ"
    },
    "reads": {
        "boy": "ಓದುತ್ತಾನೆ", "girl": "ಓದುತ್ತಾಳೆ",
        "i": "ಓದುತ್ತೇನೆ", "you": "ಓದುತ್ತೀಯೆ",
        "he": "ಓದುತ್ತಾನೆ", "she": "ಓದುತ್ತಾಳೆ",
        "they": "ಓದುತ್ತಾರೆ"
    }
}


def translate(sentence):
    words = sentence.lower().split()

    if len(words) < 3 or len(words) > 6:
        print("Enter a sentence containing 3 to 6 words.")
        return

    # Article removal
    words = [word for word in words if word not in articles]

    # Find the verb to separate subject, verb, and object
    verb_index = -1
    for index, word in enumerate(words):
        if word in verbs:
            verb_index = index
            break

    if verb_index <= 0:
        print("Sentence structure not supported.")
        return

    subject = words[:verb_index]
    verb = words[verb_index]
    obj = words[verb_index + 1:]

    if not obj:
        print("Object is missing.")
        return

    # Translate subject and object using the lexicon
    try:
        kannada_subject = [lexicon[word] for word in subject]
        kannada_object = [lexicon[word] for word in obj]
    except KeyError as error:
        print("Word not found in dictionary:", error)
        return

    # Subject-verb agreement
    subject_word = subject[-1]
    if subject_word not in verbs[verb]:
        print("Subject-verb combination not supported.")
        return

    kannada_verb = verbs[verb][subject_word]

    # SVO to SOV transformation: Subject + Object + Verb
    result = kannada_subject + kannada_object + [kannada_verb]

    print("English:", sentence)
    print("Kannada:", " ".join(result))


sentence = input("Enter English sentence (3-6 words): ")
translate(sentence)
