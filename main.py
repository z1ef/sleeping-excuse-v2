# Funniest Excuse for Sleeping Through Your Alarm — make.fun entry (v2).
#
# v1's mechanism was dream-me hitting snooze inside a dream; it scored
# weakly (judge 438640, rank 3875/5432 in blind round 1), so v2 uses a
# different mechanism: the alarm itself conspires to keep the sleeper
# asleep. Candidates considered (all single spoken excuses blurted out
# after oversleeping, first-person voice):
# 1. "Sorry — my roommate Dave bet me $5 I'd sleep through my alarm;
#    he let it ring out, then held out his hand for the money."
#    (named person, one countable stake, the collection already in
#    motion; strong, held as runner-up — but the laugh needs the
#    listener to infer why Dave stayed silent)
# 2. "My alarm went off at 7, but my dog Biscuit had already buried
#    my phone under 3 couch cushions — he's still sitting on them."
#    (named dog, countable cushions, consequence in motion; the
#    dog-hid-the-phone image is a well-worn stock scene)
# 3. "I booked a hotel wake-up call; Marco at the front desk called
#    at 7, heard me snore, and upgraded me to 'do not disturb.'"
#    (named person and a good kicker, but no countable quantity and
#    the hotel setting is a stretch for a muttered excuse)
# 4. The Alexa line below (chosen): the sleeper outsourced the alarm
#    to a smart speaker, and the speaker betrayed the job — it
#    whispered "five more minutes" 8 times instead of waking anyone,
#    and is still playing ocean sounds, actively keeping the room
#    asleep. Setup in the first clause (Alexa set as the 7 a.m.
#    alarm), one countable absurd quantity (8 whispered reprieves),
#    a consequence already in motion (the ocean sounds), and the
#    punchline in the final clause. It sounds like something muttered
#    half asleep, the believable detail (a speaker that soothes
#    instead of waking) makes the lie funnier, and there is no
#    dead-phone or broken-alarm stock line.
#
# program/v1 file channel: the grader runs this with stdin closed and
# reads /output/entry.txt. This program never reads stdin; it writes
# exactly the one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
# /output/entry.txt). It never chmods, removes, or renames the output
# directory itself — the grader runs as uid 65534 with a root-owned
# /output mount, where touching the directory would fail. No network
# calls, no subprocess; the line is a constant, so the output is
# deterministic.

import os
import sys

# The line. Gate (competition.yaml): UTF-8 text of 1 to 140
# characters, not only white space. The apology comes first
# ("Sorry"), the excuse is one concrete scene (the smart speaker
# hired as the alarm, whispering reprieves instead of waking the
# sleeper), and the last clause lands the punchline: the alarm is
# still playing ocean sounds. Revision pass: "is now playing"
# became "is still playing", so the consequence reads as ongoing
# at the very moment the excuse is muttered — the speaker has not
# stopped keeping the room asleep. Measured after the revision:
# 116 characters, 118 UTF-8 bytes (the em dash accounts for the
# two extra bytes), 24 characters of headroom under the 140 cap.
LINE = (
    "Sorry — I set Alexa as my 7 a.m. alarm; she whispered "
    "'five more minutes' 8 times and is still playing ocean sounds."
)

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count gate but
    # garble the judge's copy; reject them so the file the grader
    # reads is exactly the printable line checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is treated as
    # unset: it is a mis-set environment, not a request to write
    # nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one line, so
    # what the grader reads is what check_line approved, byte for
    # byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Prove the round trip: read the file back and refuse to finish
    # if it is not exactly the line. A silent short write would hand
    # the judge a truncated joke, so fail loudly here instead.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
