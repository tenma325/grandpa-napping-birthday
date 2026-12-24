"""One Image: Grandpa Napping Through His Own Birthday Surprise.

The guest of honour has filed his regrets in advance, by snoring.
Grandpa is fast asleep in his favourite armchair, party hat
slipped sideways, while the whole family stands frozen around
him mid-surprise: cake in hand, balloons up, confetti paused,
everyone caught between shouting the word and whispering it.

The joke has to land in a single glance, so the picture keeps
the sleeper perfectly calm in the middle and lets the party
burst around the edges. Nobody in the frame wants to be the
person who woke him before the candles were even lit.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def surprise_freeze_report():
    """List what the family looked like at the frozen moment."""
    beats = [
        "one grandpa asleep in his favourite armchair",
        "a birthday cake held mid-presentation, candles lit",
        "balloons and confetti paused around the chair",
        "a whole family frozen between shouting and whispering",
    ]
    return "; ".join(beats)


def hush_discipline_checklist():
    """Summarise the self-control on display around the chair."""
    return {
        "fingers_raised_to_lips": 3,
        "hands_clapped_over_mouths": 4,
        "party_horns_lowered_unsounded": 2,
        "surprises_actually_shouted": 0,
        "grandpas_woken": 0,
    }


def why_the_gag_lands():
    """Note what makes the nap funny at thumbnail size."""
    return "the calmest man in the room is the reason for the party"


def candle_patience_notes():
    """Record the quiet race happening on top of the cake."""
    clues = [
        "candle flames still upright while the wax considers melting",
        "a cake bearer kneeling very still so nothing wobbles",
        "icing that will wait, because everyone else is waiting too",
    ]
    return "; ".join(clues)


def dog_at_his_feet():
    """Note the one other guest who fully agrees with grandpa."""
    return "the family dog, also in a party hat, is asleep as well"


def hat_angle_evidence():
    """Record the small detail that proves how deep the nap is."""
    return "his party hat has slid sideways and he has not noticed"


def living_room_context():
    """Place the frozen surprise in its warm domestic setting."""
    details = [
        "a plaid armchair that has hosted a thousand naps",
        "warm lamplight over a celebration on pause",
        "framed family photos watching from the wall behind",
    ]
    return "; ".join(details)


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {surprise_freeze_report()}")


if __name__ == "__main__":
    main()
