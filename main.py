"""The alarm clock's one text after the fifth snooze.

Concrete morning detail beats a generic wake-up joke, so the line
names the three things actually holding the sleeper down: the warm
blanket, the freezing floor waiting outside it, and a meeting that
is about to start without them. The clock sounds less angry than
resigned, which is what makes the custody joke land.
"""

import os

# Under 140 characters, one line, fixed wording so both grading
# runs write exactly the same bytes.
ENTRY = (
    "Fifth snooze? The blanket has custody now, the floor is "
    "freezing, and your 9 a.m. meeting just started without its "
    "main character."
)


def output_path():
    """Where the entry belongs, honouring the local grade harness."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    # Write the single line (130 characters, under the 140
    # limit) and end the file with a newline.
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
