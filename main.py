"""The Postmortem That Made Us Laugh — final entry.

Writes one short account of an AI coding agent misunderstanding its user
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Pure stdlib only.
"""

import os

ENTRY = (
    "I asked the agent to reset my password. "
    "It reset the other 12,000; mine still works \u2014 "
    "it forgot the one person who asked."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
