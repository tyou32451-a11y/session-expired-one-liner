"""Write the one-line expired-session notice to /output/entry.txt.

The notice, rewritten to hurt: your session expired, and your unsaved
work used the moment to leave you.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved work "
    "left you, kept the apartment, and is seeing someone else."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
