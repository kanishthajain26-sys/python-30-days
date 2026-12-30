person1 = {"Aman", "Riya", "Kanishtha", "Rahul"}
person2 = {"Riya", "Rahul", "Priya", "Neha"}

common_friends = person1.intersection(person2)

all_friends = person1.union(person2)

unique_person1 = person1.difference(person2)

unique_person2 = person2.difference(person1)

print("Common Friends:", common_friends)
print("All Friends:", all_friends)
print("Person 1 Unique Friends:", unique_person1)
print("Person 2 Unique Friends:", unique_person2)