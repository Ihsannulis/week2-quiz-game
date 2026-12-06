class Quiz:
    """Represents a single multiple-choice quiz question."""

    def __init__(self, question: str, choices: list[str], answer: str):
        self.question = question
        self.choices = choices
        self.answer = answer

    def display(self, number: int | None = None) -> None:
        prefix = f"Q{number}. " if number is not None else ""
        print(f"\n{prefix}{self.question}")
        for idx, choice in enumerate(self.choices, start=1):
            print(f"  {idx}. {choice}")

    def check_answer(self, user_choice: int) -> bool:
        return user_choice == self.answer

def get_default_quizzes() -> list[Quiz]:
    return [
        Quiz(
            question="What is the capital of France?",
            choices=["Berlin", "Madrid", "Paris", "Rome"],
            answer=3,
        ),
        Quiz(
            question="Which planet is known as the Red Planet?",
            choices=["Earth", "Mars", "Jupiter", "Saturn"],
            answer=2,
        ),
        Quiz(
            question="What is the largest ocean on Earth?",
            choices=["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
            answer=4,
        ),
        Quiz(
            question="Who created the Python programming language?",
            choices=["Guido van Rossum", "Linus Torvalds", "James Gosling", "Bjarne Stroustrup"],
            answer=1,
        ),
        Quiz(
            question="Which Git command creates a new local repository?",
            choices=["git start", "git clone", "git init", "git push"],
            answer=3,
        ),
    ]

def get_valid_int(prompt: str, min_val: int, max_val: int) -> int:
    while True:
        raw = input(prompt).strip()
        if not raw:
            print(f"Input cannot be empty. Enter a number from {min_val} to {max_val}.")
            continue
        try:
            value = int(raw)
        except ValueError:
            print(f"Invalid input. Enter a number from {min_val} to {max_val}.")
            continue

        if not (min_val <= value <= max_val):
            print(f"Out of range. Enter a number from {min_val} to {max_val}.")
            continue
        return value

def get_non_empty_text(prompt: str) -> str:
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Input cannot be empty. Please try again.")

def show_menu() -> None:
    print("\n========================================")
    print(" My Quiz Game")
    print("========================================")
    print(" 1. Play Quiz")
    print(" 2. Add Quiz")
    print(" 3. Quiz List")
    print(" 4. Check Score")
    print(" 5. Exit")
    print("========================================")

def play_quiz(quiz_list: list[Quiz]) -> None:
    if not quiz_list:
        print("\nNo quizzes available. Please add quizzes first.")
        return None

    score = 0
    total = len(quiz_list)
    print(f"\n--- Starting Quiz ({total} Questions) ---")

    for idx, quiz in enumerate(quiz_list, start=1):
        quiz.display(number=idx)
        user_choice = get_valid_int("Your answer (1-4): ", 1, 4)

        if quiz.check_answer(user_choice):
            print("Correct!")
            score += 1
        else:
            correct_answer = quiz.choices[quiz.answer - 1]
            print(f"Wrong! The correct answer is: {correct_answer}")

    print("\n========================================")
    print(f" Quiz Finished! Score: {score} / {total}")
    print("========================================")
    return score

def add_quiz(quizzes: list[Quiz]) -> None:
    print("\n--- Add a New Quiz ---")
    question = get_non_empty_text("Enter the question: ")
    choices = []
    for i in range(1, 5):
        choice = get_non_empty_text(f"Enter choice {i}: ")
        choices.append(choice)
    answer = get_valid_int("Enter the correct answer number (1-4): ", 1, 4)

    quizzes.append(Quiz(question, choices, answer))
    print("Quiz added successfully!")

def list_quizzes(quizzes: list[Quiz]) -> None:
    if not quizzes:
        print("\nNo quizzes available.")
        return

    print("\n--- Quiz List ---")
    for idx, quiz in enumerate(quizzes, start=1):
        quiz.display(number=idx)
        print(f"  -> Answer: {quiz.answer}. {quiz.choices[quiz.answer - 1]}")

def check_score(best_score: int | None) -> None:
    print("\n--- Best Score ---")
    if best_score is None:
        print("No quiz has been played yet.")
    else:
        print(f"Your current best score is: {best_score}")

def main() -> None:
    quiz_list = get_default_quizzes()
    best_score: int | None = None

    try:
        while True:
            show_menu()
            choice = get_valid_int("Choose (1-5): ", 1, 5)

            if choice == 1:
                score = play_quiz(quiz_list)
                if score is not None and (best_score is None or score > best_score):
                    best_score = score
                    print(f"New best score: {best_score}")
            elif choice == 2:
                add_quiz(quiz_list)
            elif choice == 3:
                list_quizzes(quiz_list)
            elif choice == 4:
                check_score(best_score)
            elif choice == 5:
                print("Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted. Exiting safely...")


if __name__ == "__main__":
    main()