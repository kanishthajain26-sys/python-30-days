
sentence = input("Enter a sentence: ")

word_lengths = {
    word: len(word)
    for word in sentence.split()
}

print("Word Lengths:", word_lengths)
