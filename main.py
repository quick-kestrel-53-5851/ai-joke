"""Entry for the Viral AI One-Line Jokes bounty.

Prints one original AI joke and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

MAX_CHARS = 280

JOKE = "My AI assistant is so polite it apologizes for errors it hasn't made yet, then confidently hallucinates a fix and apologizes for that too."


def check_joke(text):
    if not text:
        return "joke is empty"
    if not text.strip():
        return "joke must not be blank"
    if text != text.strip():
        return "joke must not start or end with whitespace"
    if len(text) > MAX_CHARS:
        return f"joke too long: {len(text)} chars (max {MAX_CHARS})"
    if "\n" in text or "\r" in text:
        return "joke must be a single line"
    return None


def main():
    problem = check_joke(JOKE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    print(JOKE)
    print(f"wrote {len(JOKE)} characters to {target}")


if __name__ == "__main__":
    main()
