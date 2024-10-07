"""Interactive command-line menu for the multilingual stemmer."""

from stemmer import process_file

LANGUAGES = ["english", "spanish", "french", "german"]


def get_user_choice() -> str:
    print("\nSelect a language:")
    print("1. English")
    print("2. Spanish")
    print("3. French")
    print("4. German")
    print("5. Quit")
    return input("Enter your choice (1-5): ").strip().lower()


def run_interactive() -> None:
    while True:
        choice = get_user_choice()
        if choice in ("5", "quit"):
            print("Exiting...")
            return

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please select a valid option.")
            continue

        language = LANGUAGES[int(choice) - 1]
        print(f"\nYou selected: {language}")

        input_file = f"data/Input{language.title()}.txt"
        output_file = f"Output{language.title()}.txt"
        process_file(language, input_file, output_file)

        while True:
            cont = input("Do you want to process another file (y/n)? ").strip().lower()
            if cont not in ["y", "n"]:
                print("Invalid choice. Please enter 'y' or 'n'.")
                continue
            break

        if cont == "n":
            print("Exiting...")
            return


if __name__ == "__main__":
    run_interactive()
