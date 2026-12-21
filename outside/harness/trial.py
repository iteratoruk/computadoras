"""A trial at the bench. Outside the seal.

Seat the PROMs, switch on, strike one key at a time and wait for her printer
to fall quiet. The room keeps what the printer printed, in order, and nothing
else: no trace, no register, no memory cell.
"""
from harness import teleprinter
from harness.node import Node, Silence, Stopped

# Wall-clock seconds with nothing printed before the room calls her printer quiet.
# The room's node runs some two hundred times as fast as the bench, so this is many seconds on the line.
QUIET = 0.1
# Emulated seconds a trial may last. The checks' ten minutes are too few for a trial typed key by key.
LINE_SECONDS = 3600


# The hand switch of sheet 3 is moved in a trial as a key is struck.
_S2 = {"<S2 to the line>": "the line terminals", "<S2 to her machine>": "her machine"}


# Between two keys: she strikes the second as fast as her machine will send it, without waiting for the printer.
AT_ONCE = "<and at once>"


class Seen:
    """What her printer printed: before the first key, and after each key in turn."""

    def __init__(self, printed, case):
        self.printed = printed
        self._case = case

    def page(self):
        return teleprinter.page([character for after in self.printed for character in after], case=self._case)

    def told(self, keys, since=0):
        """The trial as the room tells it: after each step, the lines of her page that changed, and her keyboard's lock.

        No shift is named. She cannot read one on her page. She can feel which keys are locked.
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
            elif place:
                lines.append(f"she strikes {step}" + (", and at once" if hurried else ""))
            else:
                lines.append(step)
            if hurried:
                continue
            before = teleprinter.page(so_far, case=self._case)
            so_far = [character for printed in self.printed[:place + 1] for character in printed]
            now = teleprinter.page(so_far, case=self._case)
            if now == before:
                lines.append("   nothing on the page")
            else:
                lines.extend(f"   |{line}" for line in now[len(before) - 1:])
            case = _case_after(so_far, self._case)
            if case != was:
                lines.append("   the figure keys are locked" if case == "letters" else "   the keys that carry only a letter are locked")
                was = case
        return told


def trial(proms, keys, case="letters", seats=("4002-1",) * 4, quiet=QUIET, line_seconds=LINE_SECONDS):
    """Run one trial of the bench node and return what was seen.

    keys are named as her keyboard has them, and the hand switch is moved by
    <S2 to the line> and <S2 to her machine>. <and at once> between two keys
    strikes the second with no wait. case is the case her machine was left in. Her keyboard follows her printer's case, and a locked key is refused.
    """
    printed, now = [], case
    with Node("banco", proms, seats=seats, seconds=line_seconds) as node:
        printed.append(_until_quiet(node, quiet))
        for place, name in enumerate(keys):
            now = _case_after(printed[-1], now)
            if name == AT_ONCE:
                printed.append([])
                continue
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
            hurried = keys[place + 1:place + 2] == [AT_ONCE]
            printed.append([] if hurried else _until_quiet(node, quiet))
    return Seen(printed, case)


def _case_after(characters, case):
    for character in characters:
        case = teleprinter.case_after(character, case)
    return case


def _until_quiet(node, quiet):
    characters = []
    while True:
        try:
            characters.append(node.teleprinter.read(patience=quiet))
        except Stopped:
            raise
        except Silence:
            return characters
