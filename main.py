#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the last words of a
phone as its battery hits 1% — Low Power Mode as hospice, a parting
shot at the owner's screen time and the 47 tabs he blames on the phone.
Pure stdlib; no network, no secrets, no hard-coded output paths.
"""

import os
from pathlib import Path

LINE = (
    # Hospice, not a charger plea: Low Power Mode is the true detail,
    # the punchline is the owner's 11-hour screen time and the tabs.
    "Low Power Mode was hospice and we both knew it. Tell my owner "
    "his screen time was 11 hours a day \u2014 and the 47 open tabs "
    "were his idea, not mine."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-200 UTF-8 chars, one line,
    # not only white space. Fail loudly here rather than ship an invalid
    # entry; a phone's last words end on the punchline, full stop.
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE.strip(), "entry must be a single line"
    assert LINE.endswith("."), "entry must end on its punchline"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
