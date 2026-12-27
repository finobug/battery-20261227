"""Battery at 12 percent: one-line excuse, triage-nurse angle.

The battery is not panicking; it is sorting apps the way an emergency
room sorts patients, and only the useful ones get a bed.
"""

import os

# Final line: triage voice, three fates, punchline on the soup video.
LINE = (
    "At 12% I'm triage, not dying: Maps gets the bed, your ex's texts "
    "get a chair, and that 4K soup video is sent home to die."
)
MAX_CHARS = 140


def render() -> str:
    """Return the single entry line, checked against the gate."""
    line = " ".join(LINE.split())
    assert line, "entry line must not be empty"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line, "entry must stay on one line"
    return line


def output_path() -> str:
    """Grader writes to /output; local runs fall back to ./output."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = render() + "\n"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
