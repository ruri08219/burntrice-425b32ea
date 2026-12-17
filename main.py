"""Save the Burnt Rice - three-step kitchen rescue for make.fun.

Writes exactly three short steps to /output/entry.txt. The rescue
stops the damage first (off heat, no stirring, so scorched grains
and smoke stay at the bottom), lifts only the loose top layer into
a warm bowl with a tactile stop cue, then deodorizes without
wetting: spreading the rice thin lets steam carry volatile smoke
compounds away instead of condensing back into the grains, so the
burnt smell drops and the grains stay separate, not mushy.
"""

import os
import sys

TEXT = """1. Off heat now; don't stir \u2014 stirring pulls scorched grains and smoke into clean rice.
2. Spoon loose top rice into a warm bowl, leaving crust untouched; stop when spoon drags.
3. Spread thin 2 minutes so smoky steam vents away, then fluff gently; grains stay separate."""


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-280 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-280")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def check_steps(text):
    """Exactly three numbered steps, in order 1, 2, 3, and nothing else.

    Also pin the rescue mechanism so a careless edit cannot silently
    drop it: step 1 must forbid stirring, step 2 must leave the crust
    untouched, and step 3 must vent the smoky steam.
    """
    lines = [line for line in text.strip().splitlines() if line.strip()]
    if len(lines) != 3:
        raise SystemExit(f"steps: expected exactly 3 lines, got {len(lines)}")
    for want, line in zip(("1.", "2.", "3."), lines):
        if not line.startswith(want):
            raise SystemExit(f"steps: line must start with {want!r}: {line!r}")
        if not line.endswith("."):
            raise SystemExit(f"steps: step {want} must end with a period")
    guards = ("don't stir", "crust untouched", "steam vents")
    for guard, line in zip(guards, lines):
        if guard not in line:
            raise SystemExit(f"steps: missing guard {guard!r} in {line!r}")


def normalize(text):
    """Trim trailing spaces per line and end with exactly one newline."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines) + "\n"


def main():
    entry = normalize(TEXT)
    body = entry.rstrip("\n")
    check_gate(body)
    check_steps(body)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(out, encoding="utf-8") as f:
        if f.read() != entry:
            raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
