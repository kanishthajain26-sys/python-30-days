paragraph = input("Enter a paragraph: ")

words = paragraph.lower().split()

unique_words = set()

for word in words:
    word = word.strip(".,!?;:\"'()")
    if word:
        unique_words.add(word)

sorted_words = sorted(unique_words)

print("Unique Words:")

for word in sorted_words:
    print(word)