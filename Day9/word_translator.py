translator = {
    "hello": "नमस्ते",
    "good": "अच्छा",
    "morning": "सुबह",
    "water": "पानी",
    "food": "खाना",
    "book": "किताब",
    "love": "प्यार",
    "friend": "दोस्त",
    "thank": "धन्यवाद",
    "you": "तुम"
}

sentence = input("Enter an English sentence: ")

words = sentence.lower().split()

translated_words = []

for word in words:

    if word in translator:
        translated_words.append(translator[word])
    else:
        translated_words.append(word)

print("Translated Sentence:", " ".join(translated_words))