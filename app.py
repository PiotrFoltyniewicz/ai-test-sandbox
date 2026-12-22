import argparse
import json


def count_text(text: str) -> dict[str, int]:
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(text.splitlines()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Policz znaki, słowa i wiersze tekstu.")
    parser.add_argument("text", help="Tekst do analizy")
    args = parser.parse_args()
    print(json.dumps(count_text(args.text)))


if __name__ == "__main__":
    main()
