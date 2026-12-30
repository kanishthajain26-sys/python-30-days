numbers = [10, 20, 10, 30, 20, 40, 50, 30]

unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Original List:", numbers)
print("List Without Duplicates:", unique_numbers)