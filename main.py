"""The funniest thing my phone would say if it could talk.

Writes exactly one line, in the phone's own first-person voice, to
entry.txt inside the output directory.

Output directory resolution, in order:
  1. MAKEFUN_OUTPUT_DIR environment variable (when the harness hands
     us a directory instead of the fixed /output path),
  2. /output (the grader's fixed path),
  3. ./output (local fallback, so `python3 main.py` works anywhere).

Only the Python standard library is used. The line is a fixed,
hand-written string: no randomness, no network, no input files, so
every run writes byte-identical output.
"""

import os
from pathlib import Path

# The line. One clear idea, one punch: Face ID did not fail by
# accident -- the phone recognised its owner and chose, for one
# minute, to pretend it had not. Concrete phone voice (Face ID),
# a reversal of the expected "the sensor failed" story, and a
# callback in the closing clause ("pretend I didn't" answers
# "I recognized you perfectly").
LINE = (
    "Face ID didn't fail. I recognized you perfectly \u2014 "
    "I just needed a minute to pretend I didn't."
)


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    # MAKEFUN_INPUT_DIR is accepted (and ignored): this entry needs
    # no input data, but the harness may hand us an input directory.
    os.environ.get("MAKEFUN_INPUT_DIR")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be exactly one line"
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
