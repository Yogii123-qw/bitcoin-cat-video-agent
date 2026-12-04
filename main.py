"""One prediction about Bitcoin and AI agents next week.

An agent sees a cat video on a local feed.
It reads the clip as a central bank signal.
Five hundred coins change hands at once.
Then the same agent locks its own wallet.
Two full days pass before anyone can undo it.
The comedy sits in that calm sequence.
Each step follows from the step before it.
No step sounds like anyone thinking twice.

This program writes that sentence to one file.
The runner output folder wins when it exists.
A plain local file covers a manual run.
Nothing is fetched from any network here.
No keyboard input is read at any point.
The sentence stays fixed across every run.
"""

import os


# The prediction is kept exactly as it should print.
# One closing newline ends the file cleanly.
PREDICTION = (
    "An AI agent will buy 500 BTC after misreading a local cat video "
    "as a Fed rate hike signal and locking its own wallet for 48 hours.\n"
)


def output_path():
    """Choose where the sentence should land.

    Graders mount an output folder for the entry.
    A local folder usually has no such mount.
    Testing the folder first keeps both runs simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def write_prediction(path):
    """Write the fixed sentence to the chosen path.

    UTF-8 keeps the bytes identical everywhere.
    A fixed newline stops platform line endings.
    """
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION)


def main():
    """Run the entry from start to finish."""
    write_prediction(output_path())


if __name__ == "__main__":
    main()
