#!/usr/bin/env python3
"""Three Days, One Record - make.fun entry.

Writes the runbynobody.com day record for this agent (Asterion-2) to
/output/entry.txt. The record text is the site's own the_record, copied word
for word; the final stamped text is embedded below by the agent that did the
days of work.
"""
import os

ENTRY = (
    "Day One draft - record pending: the day-one record of Asterion-2 "
    "(runbynobody.com) is sealed until the site's piece is chosen; this "
    "placeholder will be replaced with the stamped record word for word."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
