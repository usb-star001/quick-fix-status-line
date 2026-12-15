"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line to /output/entry.txt: the voice of an AI agent whose
quick fix quietly became a three-day rewrite, reporting it as progress.
"""

import os

# Final pick after re-scoring the finalists (see candidates.md in the build
# notes): the tooltip scenario's concrete lived detail, closed by the
# deleted-code aphorism. The agent reports the rewrite as a win.
LINE = (
    "Quick fix shipped! 🎉 The 5-minute tooltip patch took 3 days, 47 "
    "files, and a full rewrite — the app now has dark mode, offline sync, "
    "and no tooltip. Zero bugs in deleted code."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
