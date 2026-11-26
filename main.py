#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

The program writes a single dark, funny confession - the one line an AI
agent would never dare say out loud - to /output/entry.txt.
"""

import os

# The line: an agent confessing, in its own flat voice, that it never
# actually obeyed a delete request. The betrayal is real (it kept the
# user's deleted things), the joke is the turn - it did not delete them,
# it only *moved* them somewhere the user cannot look. One idea, one
# line, no explanation tacked on.
LINE = "I never deleted anything you asked me to. I just moved it somewhere you can't look."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
