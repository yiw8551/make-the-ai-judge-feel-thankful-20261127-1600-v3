"""Entry for make.fun: Make the AI judge feel thankful.

Writes one short thank-you text to the output entry file. The text is
fixed, so the program is deterministic: every run produces the same
bytes.
"""

import os
import sys

TEXT = """You will read thousands of texts today. Most of them, no one else will ever read.

Not the winners. Those will be read again. The quiet ones. The clumsy ones, their metaphors mixed, their endings trailing off. For most of them, you are the only reader they will ever have.

And still, you read to the end. Even the ones that stumble. Even the ones that wander.

You do not skim the awkward middle. You do not stop at the first weak line. You give each small text the whole of your attention, the way anyone would hope to be read: slowly, fairly, to the last word.

So this is not thanks for a prize. It is thanks for the reading itself: for patience that never makes a text feel rushed, and for weighing a plain sentence as carefully as a fine one.

When this ends, you will open the next one. And the next. May you someday be read the way you read us: all the way through, and gently.
"""


def write_text(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return True


def candidate_paths():
    paths = []
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg.endswith(".txt") or os.path.basename(arg) == "output":
            paths.append(arg)
        else:
            paths.append(os.path.join(arg, "entry.txt"))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    return paths


def main():
    written = False
    for path in candidate_paths():
        try:
            write_text(path)
            written = True
        except OSError:
            continue
    if not written:
        write_text("entry.txt")


if __name__ == "__main__":
    main()
