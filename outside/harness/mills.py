"""The mills that send by hand: the smallest synthetic economy. Outside the seal.

Three things are kept apart.

    the truth      what a mill made and took in on a day. The thing itself. Nothing inside the
                   seal ever sees it.
    a sending      what the mill's worker typed to CORFO about that day: lines in the pilot's
                   form, as her teleprinter prints them. A record of the thing, made by a hand
                   with a reason to shade and a habit of forgetting. It carries the day it is
                   about and the day it was sent, and nothing else.
    the account    the truth beside what the mill did to its paper. The room reads it at a gate,
                   to score a sheet, and at no other time.

Everything hidden is a function of the seed and of nothing else: one roll for each question,
taken as the dice are, from a hash of the seed and the question's own name. So a day can be
asked for in any order and gives the same answer, and adding a habit moves no figure already
given.

The figures are the room's own. No mill's output is in them.
"""
import hashlib
from dataclasses import dataclass
from datetime import timedelta

ITEMS = (1, 2, 3, 4, 5, 6)  # cloth, yarn, fibre taken in, dyes taken in, fuel, electricity
TAKEN_IN = (3, 4)           # these come by the lorry: on most days nothing comes
COMES = 0.3                 # the chance that a lorry comes on a working day
LETTERS = str.maketrans("1234567890+?", "qwertyuiopzb")  # the letters on her figure keys
SLIPS = ("in letters", "no space", "no end", "twice")


@dataclass(frozen=True)
class Habits:
    """What a mill does to its paper. Each is a chance for a day, but shades: a share added to the cloth."""
    shades: float = 0.0
    forgets: float = 0.0
    late: float = 0.0
    nothing: float = 0.0
    slips: float = 0.0


@dataclass(frozen=True)
class Mill:
    number: int
    name: str
    levels: dict
    habits: Habits = Habits()

    def __hash__(self):
        return hash(self.number)


@dataclass(frozen=True)
class Sending:
    mill: int
    about: object
    sent: object
    lines: list


@dataclass(frozen=True)
class Account:
    truth: dict
    did: tuple


def _roll(seed, *question):
    """A number from 0 up to 1, the same each time for the same seed and question."""
    words = ":".join(str(word) for word in (seed, *question))
    return int.from_bytes(hashlib.sha256(words.encode()).digest()[:8], "big") / 2**64


def _between(low, high, roll):
    return low + (high - low) * roll


def drawn(seed, names):
    """Mills whose levels and habits come from the seed, so that nobody chooses which one shades."""
    ranges = {1: (5000, 40000), 2: (1000, 8000), 3: (300, 2500), 4: (10, 100), 5: (200, 2000), 6: (3000, 30000)}
    mills = []
    for number, name in names:
        levels = {item: round(_between(low, high, _roll(seed, number, "level", item))) for item, (low, high) in ranges.items()}
        habits = Habits(
            shades=0.0 if _roll(seed, number, "honest") < 0.5 else round(_between(0.02, 0.15, _roll(seed, number, "shades")), 3),
            forgets=round(_between(0, 0.15, _roll(seed, number, "forgets")), 3),
            late=round(_between(0, 0.25, _roll(seed, number, "late")), 3),
            nothing=round(_between(0, 0.10, _roll(seed, number, "nothing")), 3),
            slips=round(_between(0, 0.30, _roll(seed, number, "slips")), 3),
        )
        mills.append(Mill(number, name, levels, habits))
    return mills


class Economy:
    def __init__(self, seed, mills, first, works=(0, 1, 2, 3, 4, 5)):
        """first is the day the mills begin to send. Nothing is sent about a day before it."""
        self.seed, self.first, self.works = seed, first, works
        self.mills = {mill.number: mill for mill in mills}

    def _worked(self, day):
        return day.weekday() in self.works

    def _next_working_day(self, day):
        day += timedelta(days=1)
        while not self._worked(day):
            day += timedelta(days=1)
        return day

    def _last_working_day(self, day):
        day -= timedelta(days=1)
        while not self._worked(day):
            day -= timedelta(days=1)
        return day

    def truth(self, number, day):
        """What the mill made and took in that day, or None on a day it did not work."""
        if not self._worked(day):
            return None
        mill, truth = self.mills[number], {}
        for item in ITEMS:
            spread = _between(0.85, 1.15, _roll(self.seed, number, day, "truth", item))
            if item in TAKEN_IN:
                comes = _roll(self.seed, number, day, "comes", item) < COMES
                truth[item] = min(999999, round(mill.levels[item] / COMES * spread)) if comes else 0
            else:
                truth[item] = min(999999, round(mill.levels[item] * spread))
        return truth

    def _paper(self, number, day):
        """The lines the mill types about a day, the day it types them, and what it did. None if it types nothing."""
        truth = self.truth(number, day)
        if truth is None or day < self.first:
            return None, None, ()
        habits = self.mills[number].habits

        def chance(what):
            return _roll(self.seed, number, day, what) < getattr(habits, what)

        if chance("nothing"):
            return None, None, ("sent nothing",)
        figures, did = dict(truth), []
        if habits.shades:
            figures[1] = min(999999, round(truth[1] * (1 + habits.shades)))
            did.append("shaded item 1")
        if chance("forgets"):
            forgotten = ITEMS[int(_roll(self.seed, number, day, "which forgotten") * len(ITEMS))]
            del figures[forgotten]
            did.append(f"forgot item {forgotten}")
        lines = [f"0 {number:03d}{day.day:02d}+?"] + [f"{item} {figure}+?" for item, figure in figures.items()]
        if chance("slips"):
            at = 1 + int(_roll(self.seed, number, day, "which line") * (len(lines) - 1))
            kind = SLIPS[int(_roll(self.seed, number, day, "which slip") * len(SLIPS))]
            item = lines[at][0]
            if kind == "in letters":
                lines[at] = lines[at].translate(LETTERS)
            elif kind == "no space":
                lines[at] = lines[at].replace(" ", "", 1)
            elif kind == "no end":
                lines[at] = lines[at][:-2]
            else:
                figure = int(lines[at][2:-2])
                place = 10 ** int(_roll(self.seed, number, day, "which figure") * len(str(figure)))
                wrong = figure + place if figure + place <= 999999 else figure - place
                lines.insert(at, f"{item} {wrong}+?")
            did.append(f"slip: item {item} sent twice" if kind == "twice" else f"slip: {kind} on item {item}")
        sent = day
        if chance("late"):
            sent = self._next_working_day(day)
            did.append("sent late")
        return lines, sent, tuple(did)

    def sendings(self, on):
        """Every sending that comes over the lines on one day: the day's own, and before it any that is late."""
        if not self._worked(on):
            return []
        came = []
        for number in self.mills:
            for about in (self._last_working_day(on), on):
                lines, sent, _ = self._paper(number, about)
                if lines and sent == on:
                    came.append(Sending(number, about, sent, lines))
        return came

    def account(self, number, day):
        """The truth beside what the mill did. For a gate, and for the checks. Never for the bench."""
        return Account(self.truth(number, day), self._paper(number, day)[2])
