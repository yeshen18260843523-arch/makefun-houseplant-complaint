"""A houseplant, seven days dry, finally texting back.

Comedy angle: the plant is not screaming — it is doing something far
more devastating, which is being calm, dignified, and quietly keeping
receipts. The joke layers three voices in one message: the speaker's
fake serenity, the succulent gossiping from the windowsill, and a
final physical punchline where the metaphor ("thin ice") turns
literal because the plant is actually crisping. Neglect is funniest
when the victim has had a whole week to rehearse the line.
"""

import os

TEXT_FROM_THE_POT = (
    "Day 7 without water: I've made peace with it, but the succulent "
    "says you're on thin ice—and honestly, so am I, literally crisping."
)

MAX_CHARS = 160


def validate(msg):
    """The plant gets one text. It must land in one text."""
    assert len(msg) <= MAX_CHARS, f"{len(msg)} chars exceeds {MAX_CHARS}"
    assert "\n" not in msg, "a single text message, not a thread"
    assert "Day 7" in msg, "the week of neglect must be explicit"
    assert "succulent" in msg, "the gossiping witness carries the joke"
    assert msg.endswith("crisping."), "end on the literal punchline"
    # Extra guard: dignity first, menace second — order is the timing.
    assert msg.index("made peace") < msg.index("thin ice") < msg.index("crisping")


def send():
    validate(TEXT_FROM_THE_POT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as leaf:
        leaf.write(TEXT_FROM_THE_POT)
    print(TEXT_FROM_THE_POT)


if __name__ == "__main__":
    send()
