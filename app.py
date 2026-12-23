import argparse
import json


def count_text(text: str, unique: bool = False) -> dict[str, int]:
    words = text.split()
    result = {
        "characters": len(text),
        "words": len(words),
        "lines": len(text.splitlines()),
    }
    if unique:
        result["unique_words"] = len({word.casefold() for word in words})
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Policz znaki, słowa i wiersze tekstu.")
    parser.add_argument("text", help="Tekst do analizy")
    parser.add_argument(
        "--unique",
        action="store_true",
        help="Policz również unikalne słowa bez rozróżniania wielkości liter",
    )
    args = parser.parse_args()
    print(json.dumps(count_text(args.text, unique=args.unique)))


if __name__ == "__main__":
    main()
