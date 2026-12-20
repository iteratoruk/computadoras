"""The check an order passes before it goes to the courier. Outside the seal.

It reads Peter's list as he wrote it and changes nothing in it. A line of the
list starts with a quantity. Each line must name a part in the catalogue, and
the part must be on sale by the week of the order.
"""
import re
from collections import namedtuple

from harness import catalogue

Refusal = namedtuple("Refusal", "line_number part reason")

_STARTS_WITH_A_QUANTITY = re.compile(r"^\s+(\d+)\s+(\S.*)$")
_LINE = re.compile(r"^\s+(\d+)\s+(\S.*?)\s+[\d,]*\.\d\d\s+[\d,]+\.\d\d\s+\S+(\s+\d+\s+\d+)?\s*$")


def _lines(paper):
    """Yield (line number, quantity, part) for each line of the order. part is None if it cannot be read."""
    with open(paper, encoding="ascii") as order:
        for number, text in enumerate(order, 1):
            if not _STARTS_WITH_A_QUANTITY.match(text):
                continue
            read = _LINE.match(text)
            if read:
                yield number, int(read.group(1)), read.group(2)
            else:
                yield number, None, _STARTS_WITH_A_QUANTITY.match(text).group(2).rstrip()


def _begins_with(part, name):
    return part == name or part.startswith(name + " ") or part.startswith(name + ",")


def _catalogue_name(part):
    """The catalogue's name for what the line orders. The line may add a description after it.

    The longest name wins, so that a mica capacitor is not taken for something
    shorter. A lot is an order line of a class.
    """
    if part.startswith("lot: "):
        part, names = part[len("lot: "):], catalogue.classes()
    else:
        names = catalogue.names()
    fitting = [name for name in names if _begins_with(part, name)]
    return max(fitting, key=len) if fitting else None


def refusals(paper, week):
    """Every line of the order the catalogue refuses in the given week of the campaign."""
    refused = []
    for number, quantity, part in _lines(paper):
        if quantity is None:
            refused.append(Refusal(number, part, "the line cannot be read"))
            continue
        name = _catalogue_name(part)
        if name is None:
            refused.append(Refusal(number, part, "not in the parts catalogue"))
        elif week < catalogue.first_week(name):
            refused.append(Refusal(number, part, f"not on sale before week {catalogue.first_week(name)}"))
    return refused


def units(paper):
    """The units of the order, as the suitcase carries them. A unit is one piece, and a lot is one unit."""
    carried = []
    for number, quantity, part in _lines(paper):
        if quantity is None:
            raise ValueError(f"{paper}:{number}: the line cannot be read")
        if part.startswith("lot:"):
            carried.append(part)
        else:
            carried.extend(f"{part} #{piece}" for piece in range(1, quantity + 1))
    return carried
