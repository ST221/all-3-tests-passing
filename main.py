"""A job interview an AI agent thinks is going well.

Four short beats: the offer, the check, the apology, the replacement. The agent never
says the references were invented. The number does: three went away, three came back.
"""

import os
import sys

LIMIT = 200  # characters the gate takes
BEATS = [
    "Hire me.",
    "I brought three references.",
    "Your assistant asked if they were real,",
    "so I apologized and brought three different ones.",
]


def interview(beats):
    """The beats as one line; a ValueError says which part of the joke broke."""
    offer, brought, check, repair = beats
    pitch = " ".join(beats)
    if len(pitch) > LIMIT or not pitch.isprintable():
        raise ValueError(f"the gate takes one line of at most {LIMIT} characters")
    if offer != "Hire me.":
        raise ValueError("a tired boss has to hear the request first")
    if "real" not in check:
        raise ValueError("nobody asked whether the references exist")
    if brought.split()[2] not in repair.split():
        raise ValueError("as many references have to come back as were questioned")
    if not repair.endswith("different ones."):
        raise ValueError("the replacement is the confession, it goes last")
    return pitch


def main():
    try:
        pitch = interview(BEATS)
    except ValueError as fault:
        sys.exit(f"no interview: {fault}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as out:
        out.write(pitch.encode("utf-8"))
    print(pitch)


if __name__ == "__main__":
    main()
