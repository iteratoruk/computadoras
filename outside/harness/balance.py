"""A round of material balance for cloth, in FOCAL of 1969 on the sector machine's stand-in. Outside the seal.

A rehearsal of the room's own, to price the thing before anybody designs it. Nothing here is
Peter's, and nothing run here exists in the fiction.

The sector holds a target for cloth and a supply of yarn. It offers each of twenty mills a quota.
Each mill answers on the line with two figures: the cloth it takes, which its own capacity bounds,
and the yarn that needs by its own norm. The sector holds no mill's capacity and no mill's norm.
What was not placed is offered again in equal parts, until it is under a hundredth of the target,
or no mill takes more, or the yarn does not reach.

The mills are the room's and are played by the room. Their answers are worked beforehand by
worked(), which does the round as the program does it, and typed at FOCAL in order. in_focal()
then proves that FOCAL offered each mill what worked() said it would, to the metre.
"""
import re
from dataclasses import dataclass

from harness import sector
from harness.mills import _roll

PROGRAM = (
    '1.1 ASK "*"T,"*"S;SET R=0',
    "1.2 FOR J=1,20;SET X(J)=FITR(T/20)",
    "2.1 SET U=0;SET Y=0;SET P=0;SET R=R+1",
    "2.2 FOR J=1,20;DO 3",
    "2.3 IF (S-Y)2.8",
    "2.4 IF (U-T/100)2.9;IF (P-Q)2.7,2.7",
    "2.5 SET Q=P;FOR J=1,20;SET X(J)=X(J)+FITR(U/20)",
    "2.6 GOTO 2.1",
    '2.7 TYPE !"CAPACITY SHORT",%6,P,R,U,!;QUIT',
    '2.8 TYPE !"YARN SHORT",%6,P,R,Y-S,!;QUIT',
    '2.9 TYPE !"SETTLED",%6,P,R,U,!;QUIT',
    '3.1 TYPE !,%2,J,%6,X(J);ASK "*"C,"*"N',
    "3.2 SET U=U+X(J)-C;SET X(J)=C;SET P=P+C;SET Y=Y+N",
)
SCALARS = "TSRUYPQJCN"


@dataclass(frozen=True)
class Mill:
    capacity: int          # metres of cloth a day
    yarn_per_metre: float  # kilograms, the mill's own norm


@dataclass(frozen=True)
class Told:
    word: str
    rounds: int
    placed: int
    short: int       # cloth not placed, or the yarn wanting, by the word
    target: int
    offered: tuple   # for each round, what each mill was offered
    taken: tuple     # what each mill holds at the end
    answers: tuple   # what the mills typed, in order

    @property
    def unplaced(self):
        return self.short if self.word != "YARN SHORT" else None


@dataclass(frozen=True)
class Seen:
    word: str
    rounds: int
    placed: int
    short: int
    offered: tuple
    run: object


def mills(seed):
    """Twenty mills of the room's own. No mill's figure is in them."""
    return tuple(
        Mill(5000 + int(_roll(seed, "balance", n, "capacity") * 35000), round(0.15 + _roll(seed, "balance", n, "norm") * 0.2, 2))
        for n in range(1, 21)
    )


def worked(the_mills, target, yarn):
    """The round as the program does it, worked by the room."""
    quota = [target // 20] * 20
    offered, answers, before, rounds = [], [], 0, 0
    while True:
        rounds += 1
        offered.append(tuple(quota))
        unplaced = need = placed = 0
        for at, mill in enumerate(the_mills):
            takes = min(quota[at], mill.capacity)
            wants = round(takes * mill.yarn_per_metre)
            answers += [str(takes), str(wants)]
            unplaced += quota[at] - takes
            quota[at] = takes
            placed += takes
            need += wants
        if yarn - need < 0:
            word, short = "YARN SHORT", need - yarn
        elif unplaced * 100 < target:
            word, short = "SETTLED", unplaced
        elif placed <= before:
            word, short = "CAPACITY SHORT", unplaced
        else:
            before = placed
            quota = [held + unplaced // 20 for held in quota]
            continue
        return Told(word, rounds, placed, short, target, tuple(offered), tuple(quota), tuple(answers))


def in_focal(the_mills, target, yarn, counted=False, instructions_between_keys=20000):
    """The same round on the stand-in: the program typed at FOCAL, then GO, then every answer in order."""
    paper = worked(the_mills, target, yarn)
    run = sector.focal(list(PROGRAM) + ["GO", str(target), str(yarn)] + list(paper.answers), instructions_between_keys, counted=counted)
    page = run.printed.decode("ascii", "replace").split("*GO", 1)[1]
    quotas = [int(quota) for _, quota in re.findall(r"=\s*(\d+)=\s*(\d+)\*", page)]
    offered = tuple(tuple(quotas[at:at + 20]) for at in range(0, len(quotas), 20))
    end = re.search(r"(CAPACITY SHORT|YARN SHORT|SETTLED)=\s*(\d+)=\s*(\d+)=\s*(-?\d+)", page)
    if not end:
        raise RuntimeError(f"FOCAL did not end the round: {page[-300:]!r}")
    return Seen(end[1], int(end[3]), int(end[2]), int(end[4]), offered, run)


def _fits(more):
    """Whether FOCAL, holding the program and every variable the round makes, takes that many variables more."""
    # FOCAL takes no line longer than 72 characters: it answers ?10.:5 and obeys the rest as a new line.
    made = ["FOR J=1,20;SET X(J)=0"] + [";".join(f"SET {name}=0" for name in half) for half in (SCALARS[:5], SCALARS[5:])]
    seen = sector.focal(list(PROGRAM) + made + [f"FOR I=1,{more};SET Z(I)=0", "TYPE Z(1)+1,!"])
    page = seen.printed.decode("ascii", "replace").split("TYPE Z(1)+1", 1)[1]
    return "1.0000" in page and "?" not in seen.printed.decode("ascii", "replace")


def variables_left(most=400):
    """How many variables more FOCAL takes with the round in it. Each is five words."""
    low, high = 0, most
    while low < high:
        middle = (low + high + 1) // 2
        if _fits(middle):
            low = middle
        else:
            high = middle - 1
    return low
