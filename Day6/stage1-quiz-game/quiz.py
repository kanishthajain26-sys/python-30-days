
questions = [
    {
        "question": "Which language are we learning?",
        "answer": "Python"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "answer": "def"
    },
    {
        "question": "Which function is used to display output?",
        "answer": "print"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "answer": "#"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "answer": "for"
    },
    {
        "question": "Which data type stores multiple values in order?",
        "answer": "list"
    },
    {
        "question": "Which method converts a string into lowercase?",
        "answer": "lower"
    },
    {
        "question": "Which keyword is used for decision making?",
        "answer": "if"
    },
    {
        "question": "Which function returns the length of a list?",
        "answer": "len"
    },
    {
        "question": "Which data type stores True or False?",
        "answer": "boolean"
    }
]


def play_quiz():
    score = 0

    print("\n========== PYTHON QUIZ GAME ==========")
    print("Answer all 10 questions!\n")

    for i, item in enumerate(questions, start=1):
        print(f"Question {i}: {item['question']}")

        user_answer = input("Your answer: ").strip()

        if user_answer.lower() == item["answer"].lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer is: {item['answer']}\n")

    total_questions = len(questions)
    percentage = (score / total_questions) * 100

    print("\n========== FINAL RESULT ==========")
    print(f"Your Score: {score}/{total_questions}")
    print(f"Percentage: {percentage}%")

    if percentage >= 80:
        print("Excellent! Great job!")
    elif percentage >= 50:
        print("Good work! Keep improving!")
    else:
        print("Keep practising! You can do it!")

    print("==================================")


while True:
    play_quiz()

    play_again = input("\nPlay again? (y/n): ").strip().lower()

    if play_again != "y":
        print("Thank you for playing!")
        break
