sentence = input("Enter a sentence: ")

vowels = {"a", "e", "i", "o", "u"}

present_vowels = set()
absent_vowels = set()

sentence = sentence.lower()

for vowel in vowels:
    if vowel in sentence:
        present_vowels.add(vowel)
    else:
        absent_vowels.add(vowel)

print("Vowels Present:", sorted(present_vowels))
print("Vowels Not Present:", sorted(absent_vowels))