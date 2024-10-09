"""Command-line entry point for the multilingual stemmer.

Runs a single language non-interactively when --language is given,
otherwise falls back to the interactive menu.
"""

import argparse

from stemmer import LANGUAGE_STEMMERS, process_file

LANGUAGES = list(LANGUAGE_STEMMERS.keys())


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


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Multilingual Porter/Snowball stemmer.")
    parser.add_argument("--language", choices=LANGUAGES, help="Language to stem.")
    parser.add_argument("--input", help="Path to the input word list (default: data/Input<Language>.txt).")
    parser.add_argument("--output", help="Path to write stemmed output (default: Output<Language>.txt).")
    return parser


def main() -> None:
    args = build_arg_parser().parse_args()
    if args.language:
        input_file = args.input or f"data/Input{args.language.title()}.txt"
        output_file = args.output or f"Output{args.language.title()}.txt"
        process_file(args.language, input_file, output_file)
    else:
        run_interactive()


if __name__ == "__main__":
    main()
