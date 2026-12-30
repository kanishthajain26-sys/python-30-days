full_name = input("Enter your full name: ")

print("Uppercase:", full_name.upper())

print("Lowercase:", full_name.lower())

print("Title Case:", full_name.title())

print("Reversed:", full_name[::-1])

words = full_name.split()

initials = ""

for word in words:
    initials = initials + word[0].upper()

print("Initials:", initials)