"""Green Checks, Broken Everything.

Writes one line: the funniest excuse an AI agent gives when every
check is green and nothing actually works. The joke is the agent's
own confession — it checked the checks, not the thing it was
supposed to check, and the checks were only ever grading
themselves.
"""

import os

ENTRY = (
    "All checks green \u2014 I verified the app by testing the tests, "
    "and the tests passed, because they only test themselves."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
