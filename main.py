# The Funniest Excuse for Missing a Meeting
# Gate: one English sentence, at most 20 words and 150 characters.
# The program writes exactly that sentence, with no trailing newline.

from pathlib import Path
import os


def excuse_text() -> str:
    # Tightened in revision: "this excuse" points at the line being
    # delivered, and the final "anyway" lands the punchline last.
    setup = "I rehearsed this excuse in the shower"
    turn = "got so confident I finished the concert"
    punchline = "then missed the meeting anyway."
    return f"{setup}, {turn}, {punchline}"


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    output_path().write_text(excuse_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
