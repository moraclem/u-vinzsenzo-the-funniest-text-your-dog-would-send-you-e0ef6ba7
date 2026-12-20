"""Write one funny text message from a dog to its owner."""

from pathlib import Path

# Guilt confession: a buried spare key, a named victim already stranded.
LINE = (
    "Sorry, I buried the spare house key by the rose bush at 6:12, "
    "so Uncle Rob is still locked out front eating gas-station jerky."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
