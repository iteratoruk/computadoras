"""Two builders' papers compared net by net. Outside the seal.

A builder's paper gives the wiring he would make as nets: a name of his own, a
colon, and the points on that net. A net is known by its points and never by
its name. The room writes no nets. It reads two papers and says where they join
different points.
"""
import re
from dataclasses import dataclass, field

OPEN, NOT_WRITTEN = "OPEN", "NOT WRITTEN"
A_POINT = re.compile(r"^[A-Za-z]+[0-9]+[A-Za-z]?\.[A-Za-z0-9+\-]+$")
A_RAIL = re.compile(r"^[+\-]?[A-Za-z0-9_/+\-]+$")


@dataclass
class Paper:
    nets: dict = field(default_factory=dict)
    open: set = field(default_factory=set)
    decided: set = field(default_factory=set)
    unread: list = field(default_factory=list)
    twice: set = field(default_factory=set)


@dataclass
class Place:
    """One place where the two papers join different points: each builder's nets there, with their points."""
    first: list
    second: list


def _point(written):
    written = written.strip().strip("`")
    if A_POINT.match(written):
        part, lead = written.split(".", 1)
        return part.upper() + "." + lead.lower()
    if A_RAIL.match(written):
        return _rail(written)
    return None


def _rail(written):
    return re.sub(r"(?<=[0-9])V$", "", written.strip().upper().replace(" ", ""))


def _order(point):
    return [int(piece) if piece.isdigit() else piece for piece in re.split(r"([0-9]+)", point)]


def read(text):
    """A builder's paper: the nets of its first part, the leads he left open, and the lines he marked as his own."""
    paper, seen, reading = Paper(), set(), False
    for line in text.splitlines():
        bare = line.strip().strip("*#").strip()
        if "THE WIRING" in bare.upper() and ":" not in bare:
            reading = True
            continue
        if "THE QUESTIONS" in bare.upper() and ":" not in bare:
            break
        if not reading or ":" not in line:
            continue
        name, _, rest = re.sub(r"^[-*]\s+", "", line.strip()).partition(":")
        rest, decided = rest.strip(), False
        if rest.endswith("*"):
            rest, decided = rest[:-1].strip(), True
        points = [_point(written) for written in rest.split(",")] if rest else []
        name = name.strip().strip("*`").strip()
        if not points or None in points:
            paper.unread.append(line.strip())
            continue
        paper.twice |= seen & set(points)
        seen |= set(points)
        if name.upper() == OPEN:
            paper.open |= set(points)
            continue
        paper.nets.setdefault(name, set()).update(points)
        if decided:
            paper.decided.add(name)
    return paper


def _parts(paper):
    return {point.split(".")[0] for points in [*paper.nets.values(), paper.open] for point in points if "." in point}


def _rails(paper):
    return {point for points in paper.nets.values() for point in points if "." not in point}


def _joined(paper, rails, parts):
    """The paper's nets as he wired them: a rail named in a net's name is on it, and two lines that share a point are one net."""
    nets = []
    for name, points in paper.nets.items():
        points = {point for point in points if "." not in point or point.split(".")[0] in parts}
        if _rail(name) in rails:
            points.add(_rail(name))
        nets.append(([name], points))
    merged = True
    while merged:
        merged = False
        for i, (names, points) in enumerate(nets):
            for j in range(i + 1, len(nets)):
                if points & nets[j][1]:
                    nets[i] = (names + nets[j][0], points | nets[j][1])
                    del nets[j]
                    merged = True
                    break
            if merged:
                break
    wired = {" + ".join(names): points for names, points in nets if points}
    on_a_net = set().union(*wired.values()) if wired else set()
    left_open = {point for point in paper.open if point.split(".")[0] in parts and point not in on_a_net}
    return wired, left_open


def _own(paper, sheets):
    """The parts of his own numbering: a number beginning with Z that stands on no sheet. With no sheets, none."""
    return {part for part in _parts(paper) if sheets and part.startswith("Z") and not re.search(rf"\b{part}\b", sheets)}


def differences(first, second, sheets=""):
    """Every place where the two papers join different points. A place is told once, with the nets of both that meet in it.

    A part of a builder's own numbering is never matched with the other builder's, whatever its number.
    """
    parts = (_parts(first) - _own(first, sheets)) & (_parts(second) - _own(second, sheets))
    rails = _rails(first) | _rails(second)
    sides = []
    for paper in (first, second):
        wired, left_open = _joined(paper, rails, parts)
        sides.append([(name, points, True) for name, points in wired.items()] + [(OPEN, {point}, False) for point in left_open])
    everything = set().union(*(points for side in sides for _, points, _ in side))
    for side in sides:
        written = set().union(*(points for _, points, _ in side)) if side else set()
        side.extend((NOT_WRITTEN, {point}, False) for point in everything - written)

    where = [{point: index for index, (_, points, _) in enumerate(side) for point in points} for side in sides]
    places, done = [], set()
    for start in range(len(sides[0])):
        if start in done:
            continue
        mine, theirs, waiting = {start}, set(), [(0, start)]
        while waiting:
            side, index = waiting.pop()
            for point in sides[side][index][1]:
                other = where[1 - side][point]
                group = theirs if side == 0 else mine
                if other not in group:
                    group.add(other)
                    waiting.append((1 - side, other))
        done |= mine
        if len(mine) == 1 and len(theirs) == 1:
            (a,), (b,) = mine, theirs
            same_kind = sides[0][a][2] == sides[1][b][2] and NOT_WRITTEN not in (sides[0][a][0], sides[1][b][0])
            if sides[0][a][1] == sides[1][b][1] and same_kind:
                continue
        places.append(Place(*(
            sorted(((sides[side][index][0], sorted(sides[side][index][1], key=_order)) for index in group),
                   key=lambda net: [_order(point) for point in net[1]])
            for side, group in ((0, mine), (1, theirs)))))
    return sorted(places, key=lambda place: min(_order(net[1][0]) for net in place.first + place.second))


def told_apart(first, second, sheets=""):
    """The parts that are not compared: a builder's own, and those the other has not. Each with its points and their nets."""
    told = []
    for paper, other in ((first, second), (second, first)):
        alone = (_parts(paper) - _parts(other)) | _own(paper, sheets)
        parts = {}
        for name, points in [*paper.nets.items(), (OPEN, paper.open)]:
            for point in points:
                if point.split(".")[0] in alone:
                    parts.setdefault(point.split(".")[0], {})[point] = name
        told.append(parts)
    return tuple(told)
