# SPDX-License-Identifier: MIT
"""Worst advice followed: winging the presentation into the wrong quarter."""
# The cost is concrete and instant: last quarter's numbers, this client.
# One line, well under the cap, no setup wasted before the confession.
import os
from pathlib import Path
TEXT = (
    "I followed 'just wing the presentation' and winged last "
    "quarter's numbers straight into this quarter's client meeting."
)
def main():
    assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
