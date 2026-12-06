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