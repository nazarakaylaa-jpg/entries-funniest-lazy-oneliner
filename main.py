#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — entry program.

Writes a single lazy one-liner (<=200 chars, one line, no trailing
newline) to /output/entry.txt.

Candidates considered (judged against the judge's brief: lazy one-liner,
twist that pays off, fresh idea, tight wording, likably lazy voice):
  E (CHOSEN): "My to-do list has one item on it: 'Write a to-do list.'
                 I've been putting it off for three weeks."
     - Twist: the one task on the list IS making the list; procrastinating
       on procrastination itself. Recursive, fresh, every word pulls.
  B: "I was going to clean my room today, but I got tired just thinking
     about it, so I took a nap to recover from the thought."
     - Good escalation (tired from the *thought*), but the "tired from
       thinking about chores" beat is more familiar than E's recursion.
  C: "I downloaded a productivity app. It said, 'You've been idle for
     6 hours.' I swiped it away - reading it felt like work."
     - Specific and modern, but the payoff is a single shrug; weaker
       than E's two-beat structure.
  D: "I joined a gym for the motivation. The most exercise I get is
     driving there and deciding not to go in."
     - Decent twist, but "gym I never visit" is a well-worn lazy joke.
  G: "I finally cleaned my room - by moving everything I didn't want to
     deal with into a drawer labeled 'later.'"
     - Nice specific image, but the punchline is predictable once the
       drawer is named.
Rejected cliches (basi, heard 100x): bed as best friend, "I'm not lazy,
I'm energy-efficient", running from responsibilities, snoozing alarms.
"""

import os

LINE = "My to-do list has exactly one item: 'Write a to-do list.' I've been putting it off for three weeks."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the one line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
