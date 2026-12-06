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


def main() -> None:
    try:
        while True:
            show_menu()
            choice = get_valid_int("Choose (1-5): ", 1, 5)

            if choice == 1:
                print("\n[Play Quiz] Feature coming soon...")
            elif choice == 2:
                print("\n[Add Quiz] Feature coming soon...")
            elif choice == 3:
                print("\n[Quiz List] Feature coming soon...")
            elif choice == 4:
                print("\n[Check Score] Feature coming soon...")
            elif choice == 5:
                print("Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted. Exiting safely...")


if __name__ == "__main__":
    main()