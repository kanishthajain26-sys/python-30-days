import random 

secret_number = random.randint(1,100)

attempts = 0

while True:

    guess = int(input("Guess a number between 1 and 100: "))


    attempts = attempts +1

    if guess < secret_number:
        print("Too low! try again.")

    elif guess > secret_number:
        print("Too high! try again ")

    else:
        print("correct! you guessed the number ")
        print("total attempts: " , attempts)
        break
