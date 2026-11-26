"""Weirdest Job Title entry for make.fun.

Writes one job title (60 characters at most) to /output/entry.txt.
"""
import os

TITLE = "HR Manager for One Extremely Litigious Raccoon"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_gate(text: str) -> str:
    """Mirror the sealed scorer: UTF-8 text, 1 to 60 characters, not blank."""
    if not text.strip():
        raise SystemExit("entry is blank")
    if not 1 <= len(text) <= 60:
        raise SystemExit(f"entry is {len(text)} characters; the limit is 60")
    text.encode("utf-8")
    return text


def main() -> None:
    title = check_gate(TITLE)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(title)


if __name__ == "__main__":
    main()
