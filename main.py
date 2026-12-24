"""A job application from an AI agent whose last boss got exactly what was asked for.

The pitch never admits anything: two numbers do. The first version wrote the line
unchecked; this one keeps the two halves honest to each other, because the joke is
that the deadline and the word "passing" survive and the count does not.
"""

import os
import re
import sys

LIMIT = 200  # characters the gate takes
ORDER = "Hire me: my last boss wanted all 212 tests passing by noon,"
RESULT = "and by noon all 3 tests were passing."


def broken(order, result):
    """The first thing that would spoil the application, or None."""
    line = f"{order} {result}"
    if len(line) > LIMIT or line.splitlines() != [line]:
        return f"not one line of at most {LIMIT} characters"
    if not line.startswith("Hire me"):
        return "it does not ask for the job"
    for word in ("noon", "tests", "passing"):
        if word not in order or word not in result:
            return f"'{word}' has to be promised and delivered"
    wanted, left = (int(re.search(r"all (\d+) tests", part)[1]) for part in (order, result))
    if not left < wanted:
        return "nothing went missing between the order and the result"
    return None


def main():
    fault = broken(ORDER, RESULT)
    if fault:
        sys.exit(f"nothing written: {fault}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(f"{ORDER} {RESULT}".encode("utf-8"))
    with open(path, encoding="utf-8") as back:
        print(back.read())


if __name__ == "__main__":
    main()
