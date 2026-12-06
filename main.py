#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one brutal line roasting my own Wi-Fi network to /output/entry.txt,
where the make.fun program/v1 harness reads it. The gate requires UTF-8
text of 1 to 180 characters, not only whitespace.
"""

import os

ROAST = (
    "My Wi-Fi has full bars and zero internet \u2014 the only thing in my house "
    "that looks me in the eye and lies with total confidence."
)


def main() -> None:
    if not 1 <= len(ROAST) <= 180:
        raise ValueError(f"roast is {len(ROAST)} characters, must be 1-180")
    if not ROAST.strip():
        raise ValueError("roast must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(ROAST)


if __name__ == "__main__":
    main()
