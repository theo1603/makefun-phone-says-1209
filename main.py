"""The funniest thing your phone would say (gate: max 200 chars).

The phone has to actually speak, in a voice only a phone has: it
knows the battery, the screen, the storage, and every habit the
owner thinks nobody saw. One clear joke idea, an earned turn, and
short enough to repeat to a friend the same day.

Candidates considered:

1. "I wish you'd charge me more and drop me less, because being
   your phone is exhausting." The phone speaks, but it is a mild
   complaint with no turn -- nobody repeats this to a friend.

2. "I'm at 3% and you're opening the camera. We both know how
   this ends." Clean battery joke and a decent turn, but the 1-3%
   battery gag is the most-used phone joke there is; it feels
   familiar before the punchline lands.

3. "Please stop shaking me to fix the Wi-Fi. I am not a snow
   globe." Good image, real owner behaviour, but it stops at the
   comparison instead of escalating, and not everyone shakes
   their phone, so half the audience is outside the joke.

4. "You set 14 alarms and snoozed every one -- I'm not your
   phone, I'm your hostage negotiator." Specific and funny, but
   the alarm-snoozing angle is well worn and the metaphor needs
   a beat too long to click.

V1 was candidate 1. Why it was revised: a tired complaint earns
a nod, not a laugh, and it uses nothing only a phone would know.
The phone's real comic asset is not its battery -- it is that it
has seen everything: every deleted draft, every 2 a.m. message
that was typed, stared at, and erased.

Final line: it opens on that exact, universally recognised habit
(the deleted 2 a.m. draft), then turns -- the phone is not a
device, it is a witness, and witnesses talk. One clear idea,
a voice only a phone could have, a small threat as the punchline,
and it survives a second read because everyone has a draft they
are glad stayed deleted.
"""

import os

LINE = (
    "I've seen every draft you deleted at 2 a.m. — I'm not a "
    "phone, I'm the only witness, and witnesses eventually talk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
