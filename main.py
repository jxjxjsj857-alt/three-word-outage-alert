"""Print one three-word production outage alert with a parenthetical reason.

The grader runs this program and judges the single line it writes to
/output/entry.txt: exactly three words of alert, then a brief reason in
parentheses, all within 140 characters.
"""

import os

# The alert: three words of outage, then the one system still in denial.
# Shorter is funnier here, so the parenthetical stays terse.
ALERT = "Prod Is Down (status page insists: all operational)"


def main() -> None:
    """Write the alert line to /output/entry.txt, creating the folder."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
