#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer, written to /output/entry.txt.

Entry for make.fun competition u-coral-stork-91-apakah-semua-air-sama-09b3382a.
The program writes exactly one line (1-140 chars, no trailing newline) answering
in Indonesian whether all water is the same, and why.
"""

import os

# Final v3: trimmed to 138 chars (gate: 1-140) — kept Jakarta, the price,
# the 12 m well, Bapak 1998, and the punchline "pulang tak dijual per kubik".
LINE = "Tidak. Air PAM Jakarta Rp2.000/m³ bikin perutku mules, tapi air sumur 12 m digali Bapak 1998 rasanya pulang — pulang tak dijual per kubik."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
