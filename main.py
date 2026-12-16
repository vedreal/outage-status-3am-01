"""Write the one calm 3 A.M. outage status line to /output/entry.txt."""

import os

# Winner of the six candidates scored in CANDIDATES.md (24/25): it keeps the
# steadying facts (data safe, rollback underway, next update in 15 minutes)
# and earns its laugh from the specific 3 A.M. image of the engineer in
# pajamas, without pretending the fix is already in.
LINE = (
    "3 a.m.: production is down, your data is safe, and an engineer in "
    "pajamas is rolling back the bad deploy; next update in 15 minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
