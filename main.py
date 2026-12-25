"""Worst Possible Final Tap.

A phone at 1 percent gives its last words to Maya: her final tap
was not the charger but "snooze" at 11:47 PM. The twist lands in
the final clause — the charger was 6 inches away in her other
hand, and the phone mourns what they could have been.
"""

import os
from pathlib import Path

LINE = (
    "Maya, I'm at 1% and your last tap was 'snooze' at 11:47 PM"
    "—tell the charger, 6 inches away in your other hand, that "
    "we could have been beautiful."
)


def main() -> None:
    # Bounty gate is 1 to 159 characters; keep the last line in the
    # 120-155 band, one line, no padding the judge would trim.
    assert 120 <= len(LINE) <= 155, len(LINE)
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert "Maya" in LINE, "the last line needs its named person"
    assert "1%" in LINE, "the phone must be clinging to 1 percent"
    assert "11:47 PM" in LINE, "the last line needs its exact time"
    assert "6 inches" in LINE, "the last line needs its exact distance"
    # Guard the joke's load-bearing beats so a future edit cannot
    # quietly drop the worst final tap, the charger in her other
    # hand, or the romantic twist in the final clause.
    assert "your last tap was 'snooze'" in LINE, "keep the worst final tap"
    assert "tell the charger" in LINE, "keep the dying phone's message"
    assert "in your other hand" in LINE, "keep the charger reveal"
    assert "we could have been beautiful" in LINE, "keep the twist"
    # The twist only lands if it stays the final clause, after the
    # snooze tap and the charger reveal, in that order.
    assert LINE.endswith("we could have been beautiful."), "twist must end the line"
    assert (
        LINE.index("your last tap was 'snooze'")
        < LINE.index("in your other hand")
        < LINE.index("we could have been beautiful")
    ), "keep tap, reveal, then twist in order"
    assert "  " not in LINE, "LINE must not contain double spaces"
    # The phone speaks in first person and addresses Maya before
    # anything else; if either slips, the voice stops being the
    # dying phone's and the line reads like a caption instead.
    assert LINE.startswith("Maya, I'm at 1%"), "phone must address Maya first"
    assert LINE.count("charger") == 1, "one charger, named once, lands harder"
    assert len(LINE) == 145, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
