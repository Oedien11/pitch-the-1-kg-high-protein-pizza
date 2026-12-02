#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun bounty).

Writes one original one-line pitch (1-200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministic.
"""
import os

PITCH = (
    "One kilo, zero guilt: 300g chicken mince, 250 g Greek-yogurt "
    "dough, 200 g light mozzarella, 250 g tomato-chickpea sauce - "
    "130 g protein, crisp golden crust, real pizza joy, in your "
    "oven in 25 minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
