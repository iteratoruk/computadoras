"""Her seat: a sitting at the machine that lasts over many visits. Outside the seal.

The room seats the PROMs once. Whoever sits strikes keys, a few at a visit.
The room keeps the keys struck since switch-on and plays the whole sitting
again on the bench node at each visit, to find what her page shows now. It
tells her only what her page shows and which keys are locked. It keeps what
was printed too. If the sitting played again prints otherwise than she was
shown, the room stops and says so: paper does not change after the fact.

She has her keyboard and nothing else. The hand switch is on the node's box
and is not hers to move from her seat.
"""
import json
import math
import os

from harness import teleprinter
from harness.trial import AT_ONCE, _MAINS, _S2, trial

# The room waits for a quiet printer after each key, and the node's clock runs on while it waits.
# So a sitting is given eight hours of the node's time. It is the room's limit and not a time at the machine.
LINE_SECONDS = 8 * 3600
# One character on the loop at 50 baud, with its stop of a bit and a half.
SECONDS_A_CHARACTER = 0.15


class NotThePageSheSaw(Exception):
    """Played again from switch-on, the sitting printed something other than what she was shown."""


class Visit:
    """What one visit showed her."""

    def __init__(self, told, seen, keys, turns, will_not_go_down=None):
        self.told = told
        self.page = seen.page()
        self.will_not_go_down = will_not_go_down
        self.keys_struck = sum(1 for key in keys if key != AT_ONCE)
        self.characters_printed = sum(len(after) for after in seen.printed)
        self.seconds_on_the_line = self.characters_printed * SECONDS_A_CHARACTER
        # Christopher's rate, 22 December 2026: a quarter of an hour to seat, half a minute a turn, a second a key,
        # and the printing at the machine's speed, rounded up to the quarter.
        self.turns = turns
        seconds = 900 + 30 * turns + self.keys_struck + self.seconds_on_the_line
        self.quarters_charged = math.ceil(seconds / 900)


class Sitting:
    def __init__(self, folder, line_seconds=LINE_SECONDS):
        self._folder = folder
        self._line_seconds = line_seconds

    def seat(self, proms):
        """The room seats the PROMs. The sitting has not begun until the node is switched on."""
        os.makedirs(self._folder, exist_ok=True)
        for name in os.listdir(self._folder):
            os.remove(os.path.join(self._folder, name))
        for number, prom in enumerate(proms):
            if prom is not None:
                with open(os.path.join(self._folder, f"prom{number}.bin"), "wb") as image:
                    image.write(prom)

    def switch_on(self):
        self._keep([], [], 0)
        return self.strike([])

    def strike(self, keys):
        """Strike these keys after all the keys of the sitting so far."""
        for key in keys:
            if key in _S2:
                raise LookupError("the hand switch is on the node's box, not at her seat")
            if key in _MAINS:
                raise LookupError("the plug is at the wall, not at her seat")
        before, shown, turns = self._kept()
        turns += 1 if keys else 0
        every = before + list(keys)
        try:
            seen, stopped_at = trial(self._proms(), every, line_seconds=self._line_seconds), None
        except teleprinter.Locked as locked:
            seen, stopped_at = locked.seen, locked.place
            every = every[:stopped_at]
        if seen.printed[:len(shown)] != shown:
            raise NotThePageSheSaw("played again, the sitting printed otherwise than she was shown. Nothing is kept of this visit.")
        self._keep(every, seen.printed, turns)
        since = len(before) + 1 if before or keys else 0
        refused = None if stopped_at is None else (before + list(keys))[stopped_at]
        return Visit(seen.told(every, since=since), seen, every, turns, will_not_go_down=refused)

    def _proms(self):
        proms = []
        for number in range(4):
            path = os.path.join(self._folder, f"prom{number}.bin")
            if os.path.exists(path):
                with open(path, "rb") as image:
                    proms.append(image.read())
            else:
                proms.append(None)
        return proms

    def _kept(self):
        with open(os.path.join(self._folder, "keys.json"), encoding="utf-8") as paper:
            sitting = json.load(paper)
        return sitting["keys"], sitting["printed"], sitting.get("turns", 0)  # a seat kept before turns were counted

    def _keep(self, keys, printed, turns):
        with open(os.path.join(self._folder, "keys.json"), "w", encoding="utf-8") as paper:
            json.dump({"keys": keys, "printed": printed, "turns": turns}, paper)
