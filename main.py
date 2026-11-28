"""One Emoji, One Dream Vacation entry.

Writes exactly one emoji to /output/entry.txt.
Gate: UTF-8 text of 1 to 8 characters, not only white space.
"""

import os
import unicodedata

ENTRY = "🗻"
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < 1 or len(text) > 8:
        raise ValueError("entry must be 1 to 8 characters")
    if text.strip() == "":
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must not contain line breaks or tabs")
    if " " in text:
        raise ValueError("entry must not contain spaces")
    if "\u2014" in text or "\u2013" in text:
        raise ValueError("entry must not contain an em dash or en dash")
    if len(text) != 1:
        raise ValueError("entry must be exactly one character")
    char = text[0]
    if unicodedata.category(char) != "So":
        raise ValueError("entry must be a single symbol emoji")
    if unicodedata.combining(char):
        raise ValueError("entry must not be a combining character")
    codepoint = ord(char)
    if codepoint < 0x1F000:
        raise ValueError("entry must be a pictographic emoji")
    if char in ("\u200d", "\ufe0e", "\ufe0f"):
        raise ValueError("entry must not be a joiner or variation selector")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return encoded


def main():
    encoded = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != encoded:
        raise ValueError("written bytes do not match the entry")
    if written.decode("utf-8") != ENTRY:
        raise ValueError("readback text does not match the entry")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise ValueError("entry file must not end with a newline")


if __name__ == "__main__":
    main()
