"""The check an order passes before it goes to the courier. Outside the seal.

It reads Peter's list as he wrote it and changes nothing in it. A line of the
list starts with a quantity. Each line must name a part in the catalogue, and
the part must be on sale by the week of the order.

A line the check refuses may be admitted by Christopher's ruling. The record
of admissions is outside/catalogue/admitted.toml. An admission is for one
line of one order.
"""
import os
import re
import tomllib
from collections import namedtuple

from harness import catalogue

Refusal = namedtuple("Refusal", "line_number part reason")

_REPOSITORY = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
_ADMITTED = os.path.join(_REPOSITORY, "outside", "catalogue", "admitted.toml")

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


def _refused_by_the_catalogue(paper, week):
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


def _rulings(paper):
    """{part: ruling} for the lines of this order that Christopher has admitted."""
    with open(_ADMITTED, "rb") as record:
        admitted = tomllib.load(record)["admitted"]
    order = os.path.relpath(os.path.realpath(paper), _REPOSITORY)
    return {entry["part"]: entry["ruling"] for entry in admitted if entry["order"] == order}


def refusals(paper, week):
    """Every line of the order that is refused in the given week of the campaign, and not admitted by ruling."""
    rulings = _rulings(paper)
    return [line for line in _refused_by_the_catalogue(paper, week) if line.part not in rulings]


def admissions(paper, week):
    """Every line the check would refuse that stands on a ruling. The reason given is the ruling."""
    rulings = _rulings(paper)
    return [Refusal(line.line_number, line.part, rulings[line.part])
            for line in _refused_by_the_catalogue(paper, week) if line.part in rulings]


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
