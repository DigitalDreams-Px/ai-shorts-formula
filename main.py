"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (278 chars, within the 1-280 gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python stdlib only.
"""

# Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt).
# Deterministic: same formula text on every run — no randomness or timestamps.

import os

FORMULA = (
    "HOOK 0-2s: 06:00 alarm, 'AI traded overnight', $412\u2192$438, loop 'win?' "
    "CAP: word-by-word, Anton white, yellow $/nums, bottom. "
    "RET 5/12/18s: 02:00 buy/03:30 sell/05:00 stall; 24s fail; "
    "28s payoff $438, Q tomorrow? "
    "TOOLS: GPT, ElevenLabs Adam, CapCut, 9:16/30fps. "
    "NEXT: same locks."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
