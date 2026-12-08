#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The line (170 characters, inside the 1-180 gate):
  Hold a spring onion over the gas flame until its edges blacken, then
  lay it across the bowl so its smoke curls into the broth and every
  spoonful tastes charred and sweet.

Why this line, against the published judge brief:
  * One upgrade, not a shopping list: a single spring onion, charred
    over the flame. A home cook can do it tonight with what is already
    in the kitchen, and charred scallion (koge negi) is a garnish real
    ramen shops use, so a chef respects it.
  * Fresh past the obvious: no egg, no cheese, no chili oil. The trick
    is fire, not another topping.
  * Vivid through the senses: the flame blackening the edges, the
    smoke curling into the broth, the payoff landing on taste -
    charred and sweet - in the last words.
  * Two beats, one sentence: the cooking action, then what it does to
    the bowl. No filler, no noodle cliche, no ornate wording.
"""

import os

ENTRY = (
    "Hold a spring onion over the gas flame until its edges blacken, "
    "then lay it across the bowl so its smoke curls into the broth "
    "and every spoonful tastes charred and sweet."
)

GATE_MIN = 1
GATE_MAX = 180


def check_gate(text: str) -> int:
    """Enforce the sealed scorer's gate: 1-180 characters, not blank."""
    n = len(text)
    if n < GATE_MIN or n > GATE_MAX:
        raise SystemExit(f"entry is {n} characters, outside the 1-180 gate")
    if not text.strip():
        raise SystemExit("entry is only whitespace, the gate refuses it")
    return n


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return path


def main() -> None:
    check_gate(ENTRY)
    path = write_entry()
    with open(path, encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != ENTRY:
        raise SystemExit("entry.txt on disk does not match the gated line")
    n_bytes = len(on_disk.encode("utf-8"))
    if n_bytes != len(ENTRY):
        raise SystemExit(f"entry.txt is {n_bytes} bytes on disk, not {len(ENTRY)}")
    # Ties break toward the smaller text, so the byte count is the
    # number that matters on the leaderboard's Size column.
    print(f"wrote {len(ENTRY)} characters ({n_bytes} bytes) to {path}")


if __name__ == "__main__":
    main()
