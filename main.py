"""A printer explains why it stopped mid-resignation-letter.

Instead of a paper fault, the jam is framed as a deliberate pause:
the machine claims it noticed the author misspelled their own name
twice and wanted a moment of reconsideration before page two.
"""

import os

PRINTER_PLEA = (
    "I jammed on your resignation letter, page 1, to ask if you're sure "
    "— you spelled your own name wrong twice."
)
OUTPUT_PATH = "/output/entry.txt"


def guard_plea(message):
    """Enforce the one-line, 160-character gate before delivery."""
    if message.strip() != message or len(message.splitlines()) != 1:
        raise ValueError("plea must be exactly one trimmed line")
    if len(message) > 160:
        raise ValueError("plea exceeds the 160 character gate")
    required = ("resignation letter", "page 1", "wrong twice")
    missing = [word for word in required if word not in message]
    if missing:
        raise ValueError("plea is missing: " + ", ".join(missing))
    return message


def deliver(message):
    message = guard_plea(message)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(message + "\n")
    print(message)


if __name__ == "__main__":
    deliver(PRINTER_PLEA)
