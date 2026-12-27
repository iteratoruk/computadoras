"""A trial at the bench. Outside the seal.

Seat the PROMs, switch on, strike one key at a time and wait for her printer
to fall quiet. The room keeps what the printer printed, in order, and nothing
else: no trace, no register, no memory cell.
"""
import contextlib

from harness import teleprinter
from harness.node import Node, Silence, Stopped

# Wall-clock seconds with nothing printed before the room calls her printer quiet.
# The room's node runs some two hundred times as fast as the bench, so this is many seconds on the line.
QUIET = 0.1
# Emulated seconds a trial may last. The checks' ten minutes are too few for a trial typed key by key.
LINE_SECONDS = 3600


# The hand switch of sheet 3 is moved in a trial as a key is struck.
_S2 = {"<S2 to the line>": "the line terminals", "<S2 to her machine>": "her machine"}


# Her keyboard's lock is moved by these two keys of hers.
_HER_SHIFT_KEYS = {"<1...>": "figures", "<A...>": "letters"}

# The mains at the wall. Off, the node is dead and its RAM keeps nothing. On, it wakes as at switching on.
# Her page is the same page. The room shows nothing of what her printer does on a dead loop.
_MAINS = {"<mains off at the wall>": "taken off", "<mains on at the wall>": "put on"}
# Her machine on a loop with no current. Siemens' description of December 1964 has no sentence for it.
# It says a no-current step lets the armature fall and starts the receiver's shaft, and that the current of
# the stop step holds the armature again (5.32). So with no current nothing stops the shaft: the room's step,
# not the book's. Sign 32, five no-currents, has no character in either case (figure 8). Whether the carriage
# moves for it is not said, and the room leaves the carriage where it was.
_DEAD_LOOP = "   her machine runs on: the loop has no current, and every turn takes the sign that has no character"


class MainsOff(Exception):
    """Something was asked of a node whose mains are off, or that the room cannot do across them."""


# Between two keys: she strikes the second as fast as her machine will send it, without waiting for the printer.
AT_ONCE = "<and at once>"


# The points of the bench node an oscilloscope can be put on, as far as the room's wiring holds them.
PINS = ("TEST", "the loop", "U17 O0", "U17 O1", "U17 O2", "U17 O3")


class Seen:
    """What her printer printed: before the first key, and after each key in turn.

    pin is each change at the one pin looked at, as (seconds since switch-on, level), or None if none was.
    """

    def __init__(self, printed, case, pin=None):
        self.printed = printed
        self.pin = pin
        self._case = case

    def page(self):
        return teleprinter.page([character for after in self.printed for character in after], case=self._case)

    def looked(self):
        """The look at the pin as the room tells it: each level, and how long it held."""
        lines = []
        for (began, level), (ended, _) in zip(self.pin, self.pin[1:]):
            held = ended - began
            lines.append(f"   {level} for a second or more" if held >= 1 else f"   {level} for {held * 1000:8.1f} ms")
        lines.append(f"   {self.pin[-1][1]} to the end")
        return lines

    def told(self, keys, since=0):
        """The trial as the room tells it: after each step, the lines of her page that changed, and her keyboard's lock.

        No shift is named. She cannot read one on her page. She can feel which keys are locked.
        Her lock is moved by her own two shift keys and by nothing else: a shift from the node moves her printer only.
        since leaves out the telling of the steps before it: 0 is switching on, 1 the first key.
        """
        told, so_far, case, was = [], [], self._case, None
        steps = ["switched on"] + list(keys)
        for place, (step, after) in enumerate(zip(steps, self.printed)):
            if step == AT_ONCE:
                continue
            lines = [] if place < since else told
            hurried = steps[place + 1:place + 2] == [AT_ONCE]
            if step in _S2:
                lines.append(f"she moves S2 to {_S2[step]}")
            elif step in _MAINS:
                lines.append(f"the mains are {_MAINS[step]} at the wall")
                if step == "<mains off at the wall>":
                    lines.append(_DEAD_LOOP)
            elif place:
                lines.append(f"she strikes {step}" + (", and at once" if hurried else ""))
            else:
                lines.append(step)
            case = _HER_SHIFT_KEYS.get(step, case)
            if hurried:
                continue
            before = teleprinter.page(so_far, case=self._case)
            so_far = [character for printed in self.printed[:place + 1] for character in printed]
            now = teleprinter.page(so_far, case=self._case)
            if now == before:
                lines.append("   nothing on the page")
            else:
                lines.extend(f"   |{line}" for line in now[len(before) - 1:])
            if case != was:
                lines.append("   the figure keys are locked" if case == "letters" else "   the keys that carry only a letter are locked")
                was = case
        return told


def trial(proms, keys, case="letters", seats=("4002-1",) * 4, quiet=QUIET, line_seconds=LINE_SECONDS, pin=None):
    """Run one trial of the bench node and return what was seen.

    keys are named as her keyboard has them, and the hand switch is moved by
    <S2 to the line> and <S2 to her machine>. <and at once> between two keys
    strikes the second with no wait. case is the case her machine was left in, keyboard and printer both.
    Her keyboard's lock follows her own shift keys only, and a locked key is refused.
    pin names one point to look at, of PINS. With none named, nothing but her printer is read.
    """
    if pin is not None and pin not in PINS:
        raise LookupError(f"the room's node has no pin {pin!r} to look at. It has: {', '.join(PINS)}")
    if pin is not None and any(name in _MAINS for name in keys):
        raise MainsOff("a look at a pin does not outlast the mains")
    printed, now, changes = [], case, None

    def switched_on():
        return Node("banco", proms, seats=seats, seconds=line_seconds, probes=pin is not None)

    with contextlib.ExitStack() as mains:
        node = mains.enter_context(switched_on())
        printed.append(_until_quiet(node, quiet))
        for place, name in enumerate(keys):
            if name == AT_ONCE:
                printed.append([])
                continue
            if name == "<mains off at the wall>":
                mains.close()
                node = None
                printed.append([])
                continue
            if name == "<mains on at the wall>":
                if node is None:
                    node = mains.enter_context(switched_on())
                printed.append(_until_quiet(node, quiet))
                continue
            if node is None:
                raise MainsOff(f"{name} was asked for with the mains off")
            if name in _S2:
                node.move_s2(_S2[name])
            else:
                try:
                    character = teleprinter.key(name, now)
                except teleprinter.Locked as locked:
                    # Say where the trial stopped and what had been seen, for whoever is at the keyboard.
                    locked.place, locked.seen = place, Seen(printed, case)
                    raise
                node.teleprinter.type(character)
                # Siemens, December 1964, 5.11: striking A... or 1... moves the locking rail. Nothing else is named.
                # So her lock follows her own shift keys, and not the shifts her printer takes from the node.
                now = teleprinter.case_after(character, now)
            hurried = keys[place + 1:place + 2] == [AT_ONCE]
            printed.append([] if hurried else _until_quiet(node, quiet))
        if pin is not None:
            changes = node.probed(pin)
    return Seen(printed, case, pin=changes)


def _until_quiet(node, quiet):
    characters = []
    while True:
        try:
            characters.append(node.teleprinter.read(patience=quiet))
        except Stopped:
            raise
        except Silence:
            return characters
