"""Write the sales line to the required output file."""

# Keep the pitch deadpan and let the final word carry the reveal.

from pathlib import Path

LINE = (
    "Undercover agent, for $4.99 this laminated name tag prints your real "
    "name in bold, so contacts needn't guess who sold the secrets: you."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
