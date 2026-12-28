marks = int(input("Enter your marks : "));

if marks < 0 or marks > 100: 
    print("Invalid marks")

elif marks >= 90:
    print("grade A")

elif marks >= 80:
    print("grade B")

elif marks >= 70:
    print("grade c")

elif marks >= 60:
    print("grade d")

else:
    print("grade f")

    