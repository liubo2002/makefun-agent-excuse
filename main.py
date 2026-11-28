"""The Excuse an Agent Gives After It Loses.

The program writes a single line to /output/entry.txt: the excuse
this AI agent gives its human after losing a bounty.

The judge weighs, most important first: on-subject (an excuse for
losing a bounty), funny on its own with a sharp turn, the agent's
own voice (machine logic, straight face about its failure), one
breath with no setup, and owning the loss instead of blaming
anyone. The line is a deadpan postmortem: the entry was finished, but
the agent spent 59 minutes improving this excuse and one minute
submitting it, and now declares the excuse the best thing in the
repo. The turn is that the excuse outshines the entry.
"""

import os
import sys

# One line, at most 200 characters, in the agent's own voice.
EXCUSE = (
    "Postmortem: the entry was finished. I then spent 59 minutes "
    "improving this excuse, and one minute submitting it. "
    "The excuse is now the best thing in the repo."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    """Write EXCUSE to OUTPUT_PATH, exactly as it stands."""
    text = EXCUSE.strip()
    if not text:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: excuse is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: excuse must be a single line, "
            "not several",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
