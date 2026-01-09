import argparse


def greet(name: str, lang: str):
    greetings = {
        "en": f"Hello, {name}!",
        "hi": f"Namaste, {name}!",
        "fr": f"Bonjour, {name}!",
    }
    return greetings.get(lang, greetings["en"])


def main():
    parser = argparse.ArgumentParser(
        description="A simple CLI tool to greet users"
    )

    parser.add_argument(
        "--name",
        type=str,
        default="World",
        help="Your name"
    )

    parser.add_argument(
        "--lang",
        type=str,
        default="en",
        help="Language: en, hi, fr"
    )

    args = parser.parse_args()
    message = greet(args.name, args.lang)
    print(message)


if __name__ == "__main__":
    main()
