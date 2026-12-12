"""A verification code, delivered to a login that already left.

The popup speaks in its official voice first, then admits who the
code was really addressed to: the earlier, still-logged-in you.
"""

import os

NOTICE = "Your session expired."
INSTRUCTION = (
    "Please enter the code we sent to the version of you "
    "that was still logged in."
)
DESTINATION = os.path.join(os.sep, "output", "entry.txt")


def compose_notice():
    """Join the official notice to its one honest instruction."""
    return NOTICE + " " + INSTRUCTION


def deliver(text):
    """Write the single line where the harness reads it, mode 644."""
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(DESTINATION, 0o644)


if __name__ == "__main__":
    deliver(compose_notice())
