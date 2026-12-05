"""Write this repo's one-line entry out for the make.fun grader."""

import os
from pathlib import Path


def locate_entry() -> Path:
    return Path(__file__).resolve().parent / "entry.txt"


def locate_output() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def load_line() -> str:
    return locate_entry().read_text(encoding="utf-8")


def store_line(line: str) -> None:
    out = locate_output()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


def run() -> None:
    line = load_line()
    if not line.strip():
        raise ValueError("entry.txt is empty")
    store_line(line)


if __name__ == "__main__":
    run()
