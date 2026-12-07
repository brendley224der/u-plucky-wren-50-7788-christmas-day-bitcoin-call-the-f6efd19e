"""Christmas Day Bitcoin Call entry.

Writes the (researched, revised) Bitcoin outlook to /output/entry.txt.
Pure standard library. Deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 December, up 7% in a day, 38% below "
    "last month, after a weekend crash to $40,953 \u2014 its lowest since "
    "January 2024. The trigger was fear: US agencies and tech firms warned "
    "AI advances threaten current encryption, and the market sold first and "
    "asked questions later. Flows confirm the panic: US spot ETFs lost "
    "$1.38bn in December's first four sessions after November's record "
    "$6.2bn outflow. Yet the snap back from $40,953 shows dip buyers "
    "remain, and supply is capped near 450 BTC a day since the April 2024 "
    "halving. The Fed meets 8\u20139 December, a 25bp hike ~90% priced; a "
    "hawkish dot plot is the main risk. Call: $44,000 on Christmas Day "
    "(range $38,000\u2013$52,000), 55% confidence. Wrong if ETF outflows top "
    "$1bn in a week or the quantum scare gains a technical basis."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
