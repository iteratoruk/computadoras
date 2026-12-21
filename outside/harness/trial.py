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
                node.teleprinter.type(teleprinter.key(name, now))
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
