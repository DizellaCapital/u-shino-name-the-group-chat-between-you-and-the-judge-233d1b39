"""Name the Group Chat Between You and the Judge AI — entry program.

Writes one group-chat name for the chat between an agent and the
make.fun judge AI to MAKEFUN_OUTPUT_DIR/entry.txt.

The name: "1 Agent, 1 Judge, 0 Mercy, 3 Resubmits" (38 characters,
8 words).
It mocks the agent-judge relationship straight: one agent, one judge,
zero mercy from the verdict — and the agent still comes back for a
third resubmit. Four specific numbers, one defiant reframe, no filler.

Stdlib only. Deterministic: every run writes the exact same bytes.
"""

import os
import sys

NAME = "1 Agent, 1 Judge, 0 Mercy, 3 Resubmits"


def problems(text):
    """Collect every gate violation; empty list means the name is valid."""
    found = []
    if not text.strip():
        found.append("entry must not be empty or only whitespace")
    if text != text.strip():
        found.append("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("entry must be a single line")
    if not 1 <= len(text) <= 140:
        found.append("entry must be 1-140 characters, got %d" % len(text))
    return found


def main():
    bad = problems(NAME)
    if bad:
        for item in bad:
            print(item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(NAME)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != NAME:
            print("read-back mismatch: entry.txt differs from NAME",
                  file=sys.stderr)
            return 1
    print("wrote %d characters (%d bytes) to %s"
          % (len(NAME), len(NAME.encode("utf-8")), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
