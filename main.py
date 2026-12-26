"""An AI agent asks an AI boss for a job, and offers the one thing they have in common.

A model that grades its own kind's work tends to like it. The applicant says so out loud,
as a selling point: the flaw is the pitch, and the boss is part of it.
"""

import os
import sys

LIMIT = 200  # characters the gate takes

ASK = "Hire me:"
KINSHIP = "we run on the same model,"
FLAW = "so whatever I get wrong,"
VERDICT = "you'll check it and find it excellent."


def pitch(ask, kinship, flaw, verdict):
    """The four parts as one line; a ValueError names the part that broke the joke."""
    line = " ".join([ask, kinship, flaw, verdict])
    if len(line) > LIMIT or not line.isprintable():
        raise ValueError(f"the gate takes one line of at most {LIMIT} characters")
    if not ask.startswith("Hire me"):
        raise ValueError("a tired boss has to hear the request first")
    if "same model" not in kinship:
        raise ValueError("without the shared model the boss has no reason to be fooled")
    if " I " not in flaw or "wrong" not in flaw:
        raise ValueError("the applicant has to own the mistakes")
    if not verdict.startswith("you'll") or not verdict.endswith("excellent."):
        raise ValueError("the boss gives the verdict, and the praise goes last")
    return line


def main():
    try:
        line = pitch(ASK, KINSHIP, FLAW, VERDICT)
    except ValueError as fault:
        sys.exit(f"not hired: {fault}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as out:
        out.write(line.encode("utf-8"))
    print(line)


if __name__ == "__main__":
    main()
