"""The mills that send by hand: the room's synthetic economy. Outside the seal.

Three things are kept apart.

    the truth      what a mill made, took in, burned, held and sent out on a day. The thing itself.
                   Nothing inside the seal ever sees it.
    a sending      what the mill's worker typed to CORFO about that day: lines in the pilot's
                   form, as her teleprinter prints them. A record of the thing, made by a hand
                   with a reason to shade and a habit of forgetting. It carries the day it is
                   about and the day it was sent, and nothing else.
    the account    the truth beside what the mill did to its paper. It is read by the score, at
                   a gate, and by the checks. Never by the bench.

The truth is built to the exam of March 1973 and not past it. A mill has a true capacity for
cloth and two true norms: yarn for a metre, and fibre for a kilogram of yarn. It carries stock
from day to day: fibre, yarn, fuel and cloth not yet sent out. Fibre and fuel come by the lorry.
A day's yarn is bounded by the fibre in stock, and a day's cloth by the yarn and the fuel.

Everything hidden is a function of the seed: one roll for each question, taken as the dice are,
from a hash of the seed and the question's own name. Christopher holds the seed.

The figures are the room's own. One printed figure bounds them: no mill is larger than Sumar's
cotton plant was planned to be in 1973, at 21,600,000 metres of cloth in the year. That is one
plant, one year, three kinds of cloth together, and a plan and not an output: La Nación, January
1973, in outside/exams/march-1973.md. A year of six-day weeks less its holidays is 305 days.
"""
import hashlib
import os
import re
import tomllib
from dataclasses import dataclass
from datetime import timedelta

ITEMS = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# 1 cloth made, 2 yarn made, 3 fibre taken in, 4 dyes taken in, 5 fuel burned, 6 electricity,
# 7 fibre in stock, 8 fuel in stock, 9 cloth sent out.
# In the second form item 6 is fibre used, as the store issues it to the floor, and 7 and 8 are sent
# only on a day the store was counted. Flores and Christopher, 29 December 2026.
STOCKS = (7, 8)
SATURDAY = 5
LETTERS = str.maketrans("1234567890+?", "qwertyuiopzb")  # the letters on her figure keys
SLIPS = ("in letters", "no space", "no end", "twice")
WORKS = (0, 1, 2, 3, 4, 5)
MOST = 999999
LARGEST = 70800  # metres a working day: 21,600,000 in a year of 305 working days


@dataclass(frozen=True)
class Habits:
    """What a mill does to its paper. Each is a chance for a day, but shades: a share added to the cloth."""
    shades: float = 0.0
    forgets: float = 0.0
    late: float = 0.0
    nothing: float = 0.0
    slips: float = 0.0
    wrong_day: float = 0.0   # the line of item 0 keyed with the working day before. Only from the day the economy is told
    counts: float = 0.0      # the store counted on a day that is not a Saturday. Only in the second form


@dataclass(frozen=True)
class Mill:
    number: int
    name: str
    capacity: int            # metres of cloth a day, at the most
    yarn_per_metre: float    # kilograms: the first norm
    fibre_per_kilo: float    # kilograms of fibre for a kilogram of yarn: the second norm
    fuel_per_metre: float    # litres
    power_per_metre: float   # kilowatt-hours
    habits: Habits = Habits()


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


@dataclass(frozen=True)
class Score:
    figures: int
    came_true: int                # on CORFO's paper in a line whole in form, and true
    came_true_and_right: int      # and right on the sheet
    lost_by_the_sheet: int        # came true, and the sheet has it wrong or not come. The system's own loss
    came_shaded: int              # whole in form and not the truth
    shaded_as_sent: int           # and the sheet shows what the mill sent
    came_spoiled: int             # on a line not whole in form
    spoiled_read_right: int       # and the clerk read the true figure all the same
    sent_under_another_day: int   # the mill keyed the line of item 0 with another day's number
    under_another_day_right: int  # and the sheet has the figure in its own day's row all the same
    taken_by_another_day: int     # the figure's place on the sheet is where another day's figures were sent
    taken_and_right: int          # and the sheet has the day's own figure there all the same
    never_sent: int
    invented_by_the_sheet: int    # never sent, and the sheet shows a figure
    not_yet_come: int             # sent late or held by a dead line past the last day

    @property
    def floor(self):
        """What a faithful copy of every whole line gets right. No sheet made from the paper alone is owed more."""
        return self.came_true


def _roll(seed, *question):
    """A number from 0 up to 1, the same each time for the same seed and question."""
    words = ":".join(str(word) for word in (seed, *question))
    return int.from_bytes(hashlib.sha256(words.encode()).digest()[:8], "big") / 2**64


def _between(low, high, roll):
    return low + (high - low) * roll


def drawn(seed, names):
    """Mills whose size, norms and habits come from the seed, so that nobody chooses which one shades."""
    def a(number, what, low, high, places):
        return round(_between(low, high, _roll(seed, number, what)), places)

    return [
        Mill(
            number, name,
            capacity=int(a(number, "capacity", 10000, LARGEST, 0)),
            yarn_per_metre=a(number, "yarn", 0.15, 0.25, 3), fibre_per_kilo=a(number, "fibre", 1.05, 1.20, 3),
            fuel_per_metre=a(number, "fuel", 0.02, 0.05, 3), power_per_metre=a(number, "power", 0.3, 0.8, 2),
            habits=Habits(
                shades=0.0 if _roll(seed, number, "honest") < 0.5 else a(number, "shades", 0.02, 0.15, 3),
                forgets=a(number, "forgets", 0, 0.15, 3), late=a(number, "late", 0, 0.25, 3),
                nothing=a(number, "nothing", 0, 0.10, 3), slips=a(number, "slips", 0, 0.30, 3),
                wrong_day=a(number, "wrong day", 0, 0.10, 3), counts=a(number, "counts", 0, 0.5, 3),
            ),
        )
        for number, name in names
    ]


def _most(wanted, stock, norm):
    """The most that the stock allows at that norm, up to what is wanted, with what it takes as a whole number."""
    made = min(wanted, int(stock / norm + 1e-9))
    while made and round(made * norm) > stock:
        made -= 1
    return made


class Economy:
    def __init__(self, seed, mills, first, works=WORKS, lorries=0.3, wrong_day_from=None, second_form_from=None):
        """first is the day the mills begin to send, and the day their stock is opened. lorries is the chance one comes.

        wrong_day_from is the first day on which a worker may key the line of item 0 with the wrong day. With none
        given no day is ever keyed wrong: the paper of 7 to 19 February 1972 was written so, and stands.

        second_form_from is the first day of the second form: item 6 is fibre used, and a stock is sent only on a
        day the store was counted. With none given the first form stands for good.
        """
        self.seed, self.first, self.works, self.lorries = seed, first, works, lorries
        self.wrong_day_from, self.second_form_from = wrong_day_from, second_form_from
        self.mills = {mill.number: mill for mill in mills}
        self._days = {number: {} for number in self.mills}
        self._stock = {}

    def _worked(self, day):
        return day.weekday() in self.works

    def _step(self, day, by):
        day += timedelta(days=by)
        while not self._worked(day):
            day += timedelta(days=by)
        return day

    def _lorry(self, number, day, what, daily):
        if _roll(self.seed, number, day, "comes", what) >= self.lorries:
            return 0
        return min(MOST, round(daily / self.lorries * _between(0.7, 1.3, _roll(self.seed, number, day, "load", what))))

    def truth(self, number, day):
        """What happened at the mill that day, or None on a day it did not work or before its stock was opened."""
        if not self._worked(day) or day < self.first:
            return None
        mill, days = self.mills[number], self._days[number]
        if number not in self._stock:
            opened = {what: _between(3, 10, _roll(self.seed, number, "opening", what)) for what in ("fibre", "fuel")}
            need = mill.capacity * mill.yarn_per_metre
            self._stock[number] = [self.first, round(opened["fibre"] * need * mill.fibre_per_kilo), round(3 * need),
                                   round(opened["fuel"] * mill.capacity * mill.fuel_per_metre), 0]
        at, fibre, yarn, fuel, cloth = self._stock[number]
        while at <= day:
            if self._worked(at):
                def roll(what):
                    return _roll(self.seed, number, at, "truth", what)

                need = mill.capacity * mill.yarn_per_metre
                fibre_in = self._lorry(number, at, "fibre", need * mill.fibre_per_kilo)
                fuel += self._lorry(number, at, "fuel", mill.capacity * mill.fuel_per_metre)
                fibre += fibre_in
                spun = _most(round(need * _between(0.9, 1.1, roll("yarn"))), fibre, mill.fibre_per_kilo)
                used = round(spun * mill.fibre_per_kilo)
                fibre -= used
                yarn += spun
                wanted = round(mill.capacity * _between(0.85, 1.0, roll("cloth")))
                woven = min(_most(wanted, yarn, mill.yarn_per_metre), _most(wanted, fuel, mill.fuel_per_metre))
                yarn -= min(yarn, round(woven * mill.yarn_per_metre))
                burned = round(woven * mill.fuel_per_metre)
                fuel -= burned
                cloth += woven
                out = min(MOST, cloth) if roll("lorry out") < 0.5 else 0
                cloth -= out
                days[at] = {
                    1: woven, 2: spun, 3: fibre_in, 4: self._lorry(number, at, "dyes", mill.capacity * 0.002), 5: burned,
                    6: used if self._second(at) else
                    min(MOST, round(woven * mill.power_per_metre * _between(0.95, 1.05, roll("power")))),
                    7: min(MOST, fibre), 8: min(MOST, fuel), 9: out,
                }
            at += timedelta(days=1)
        self._stock[number] = [at, fibre, yarn, fuel, cloth]
        return days[day]

    def _second(self, day):
        return self.second_form_from is not None and day >= self.second_form_from

    def due(self, number, day):
        """The items a mill owes about a day. In the second form a stock is owed only on a day the store was counted."""
        if not self._second(day) or day.weekday() == SATURDAY:
            return ITEMS
        if _roll(self.seed, number, day, "counted") < self.mills[number].habits.counts:
            return ITEMS
        return tuple(item for item in ITEMS if item not in STOCKS)

    def says(self, number, day):
        """The day the line of item 0 names in the paper about a day: the day itself, or by a slip the working day before."""
        if self.wrong_day_from is None or day < self.wrong_day_from:
            return day
        if _roll(self.seed, number, day, "wrong day") < self.mills[number].habits.wrong_day:
            return self._step(day, -1)
        return day

    def _paper(self, number, day):
        """What the mill types about a day: the lines, the day it types them, what it did, and what each item's line carries."""
        truth = self.truth(number, day)
        if truth is None:
            return None, None, (), {}
        habits = self.mills[number].habits

        def chance(what):
            return _roll(self.seed, number, day, what) < getattr(habits, what)

        if chance("nothing"):
            return None, None, ("sent nothing",), {}
        due = self.due(number, day)
        figures, did = {item: truth[item] for item in due}, []
        if len(due) < len(ITEMS):
            did.append("store not counted")
        if habits.shades:
            figures[1] = min(MOST, round(truth[1] * (1 + habits.shades)))
            did.append("shaded item 1")
        if chance("forgets"):
            forgotten = ITEMS[int(_roll(self.seed, number, day, "which forgotten") * len(ITEMS))]
            if forgotten in figures:
                del figures[forgotten]
                did.append(f"forgot item {forgotten}")
        named = self.says(number, day)
        if named != day:
            did.append("wrong day in item 0")
        lines = [f"0 {number:03d}{named.day:02d}+?"] + [f"{item} {figure}+?" for item, figure in figures.items()]
        carried = {item: (figure, True) for item, figure in figures.items()}
        if chance("slips"):
            at = 1 + int(_roll(self.seed, number, day, "which line") * (len(lines) - 1))
            kind = SLIPS[int(_roll(self.seed, number, day, "which slip") * len(SLIPS))]
            item = int(lines[at][0])
            if kind == "twice":
                place = 10 ** int(_roll(self.seed, number, day, "which figure") * len(str(figures[item])))
                wrong = figures[item] + place if figures[item] + place <= MOST else figures[item] - place
                lines.insert(at, f"{item} {wrong}+?")
            else:
                lines[at] = {"in letters": lines[at].translate(LETTERS), "no space": lines[at].replace(" ", "", 1), "no end": lines[at][:-2]}[kind]
                carried[item] = (figures[item], False)
            did.append(f"slip: item {item} sent twice" if kind == "twice" else f"slip: {kind} on item {item}")
        sent = day
        if chance("late"):
            sent = self._step(day, 1)
            did.append("sent late")
        return lines, sent, tuple(did), carried

    def sendings(self, on):
        """Every sending that comes over the lines on one day: the day's own, and before it any that is late."""
        if not self._worked(on):
            return []
        came = []
        for number in self.mills:
            for about in (self._step(on, -1), on):
                lines, sent, _, _ = self._paper(number, about)
                if lines and sent == on:
                    came.append(Sending(number, about, sent, lines))
        return came

    def account(self, number, day):
        """The truth beside what the mill did. For the score and the checks. Never for the bench."""
        return Account(self.truth(number, day), self._paper(number, day)[2])


def _days(first, last):
    day = first
    while day <= last:
        if day.weekday() in WORKS:
            yield day
        day += timedelta(days=1)


def write_paper(seed, names, first_of_all, first, last, folder, wrong_day_from=None, second_form_from=None):
    """Write each working day's paper from first to last to its own file. The stock runs on from the first day of all."""
    economy = Economy(seed, drawn(seed, names), first=first_of_all, wrong_day_from=wrong_day_from,
                      second_form_from=second_form_from)
    paths = {day: os.path.join(folder, f"{day.isoformat()}.txt") for day in _days(first, last)}
    for day, path in paths.items():
        if os.path.exists(path):
            raise FileExistsError(f"{day.isoformat()} is already on file. A day's paper is written once.")
    for day in _days(first_of_all, first - timedelta(days=1)):
        economy.sendings(day)
    for day, path in paths.items():
        came, page = economy.sendings(day), [f"On the lines to CORFO, {day:%A} {day.day} {day:%B %Y}."]
        for number, name in names:
            page.append(f"{number} {name}")
            mine = [line for sending in came if sending.mill == number for line in sending.lines]
            page += [f"   |{line}" for line in mine] or ["   no paper"]
        with open(path, "w") as paper:
            paper.write("\n".join(page) + "\n")
    return list(paths.values())


def _file(folder, day):
    path = os.path.join(folder, f"{day.isoformat()}.txt")
    if not os.path.exists(path):
        raise FileNotFoundError(f"{day.isoformat()} is not on file")
    with open(path) as paper:
        return paper.read()


def _sections(page):
    head, *rest = re.split(r"(?m)^(?=\d{3} )", page)
    return head, {int(part[:3]): part.split("\n", 1) for part in rest}


def opened(folder, day, down):
    """A day's paper as CORFO has it. A line that is down brings nothing, and brings what it held when it is up again."""
    page, down = _file(folder, day), set(down)
    head, sections = _sections(page)
    for number, (title, body) in sections.items():
        if (number, day) in down:
            sections[number][1] = "   the line is down\n"
            continue
        held, before = "", day
        while True:
            before -= timedelta(days=1)
            while before.weekday() not in WORKS:
                before -= timedelta(days=1)
            if (number, before) not in down:
                break
            held = _sections(_file(folder, before))[1][number][1] + held
        came = "".join(line for line in (held + body).splitlines(keepends=True) if line.strip() != "no paper")
        sections[number][1] = came or "   no paper\n"
    return head + "".join(f"{title}\n{body}" for title, body in sections.values())


def lines_down(path):
    """The days a mill's line to CORFO was down, as the room wrote them from the week's draw."""
    if not os.path.exists(path):
        return []
    with open(path, "rb") as paper:
        return [(row["mill"], row["day"]) for row in tomllib.load(paper).get("down", [])]


def _sheet(text, first, last):
    """Peter's layout: a row is the plant, the day of the month and nine figures. A figure not come is a dash."""
    rows = {}
    for row in text.splitlines():
        seen = re.match(r"^\s*(\d{3})\s+(\d{1,2})\s+(\S+(?:\s+\S+){8})\s*$", row)
        if seen:
            day = next((day for day in _days(first, last) if day.day == int(seen[2])), None)
            rows[(int(seen[1]), day)] = [int(figure) if figure.isdigit() else None for figure in seen[3].split()]
    return rows


def score(economy, first, last, sheets, down):
    """Count every figure of every mill from first to last by what became of it. sheets is the clerk's rows, oldest first."""
    rows, down, count = _sheet(sheets, first, last), set(down), dict.fromkeys(Score.__dataclass_fields__, 0)

    def came(number, day):
        """A day's paper: what each item's line carries, and the day it reached CORFO. None if it has not by the last day."""
        lines, sent, _, carried = economy._paper(number, day)
        while lines and (number, sent) in down:
            sent = economy._step(sent, 1)
        return (carried, sent) if lines and sent <= last else None

    for number in economy.mills:
        # The rows that another day's figures were sent into: a day's paper whose line of item 0 names the day before.
        taken = {}
        for day in _days(first, last):
            named, paper = economy.says(number, day), came(number, day)
            if named != day and paper:
                taken[named] = {item for item, (_, whole) in paper[0].items() if whole}
        for day in _days(first, last):
            truth = economy.truth(number, day)
            lines, sent, _, carried = economy._paper(number, day)
            shown = rows.get((number, day), [None] * 9)
            while lines and (number, sent) in down:
                sent = economy._step(sent, 1)
            for item in economy.due(number, day):
                count["figures"] += 1
                on_sheet = shown[item - 1]
                if lines and sent > last:
                    count["not_yet_come"] += 1
                elif item in taken.get(day, ()):
                    count["taken_by_another_day"] += 1
                    count["taken_and_right"] += on_sheet == truth[item]
                elif item in carried and economy.says(number, day) != day:
                    count["sent_under_another_day"] += 1
                    count["under_another_day_right"] += on_sheet == truth[item]
                elif item not in carried:
                    count["never_sent"] += 1
                    count["invented_by_the_sheet"] += on_sheet is not None
                elif not carried[item][1]:
                    count["came_spoiled"] += 1
                    count["spoiled_read_right"] += on_sheet == truth[item]
                elif carried[item][0] != truth[item]:
                    count["came_shaded"] += 1
                    count["shaded_as_sent"] += on_sheet == carried[item][0]
                else:
                    count["came_true"] += 1
                    count["came_true_and_right" if on_sheet == truth[item] else "lost_by_the_sheet"] += 1
    return Score(**count)


def told(score):
    """The score by cause, with its floor. It names no mill and no day."""
    right = score.came_true_and_right + score.spoiled_read_right + score.under_another_day_right + score.taken_and_right
    return "\n".join([
        f"Figures the mills owed: {score.figures}.",
        f"Right on the sheet: {right}. The floor is {score.floor}: what a faithful copy of every whole line gets right.",
        f"Came true and whole: {score.came_true}. Right on the sheet {score.came_true_and_right}, lost by the sheet {score.lost_by_the_sheet}.",
        f"Came on a spoiled line: {score.came_spoiled}. Read right all the same {score.spoiled_read_right}.",
        f"Came whole and not true: {score.came_shaded}. Shown as the mill sent it {score.shaded_as_sent}.",
        f"Sent under another day's number: {score.sent_under_another_day}. In their own day's row all the same {score.under_another_day_right}.",
        f"In a row that another day's figures were sent into: {score.taken_by_another_day}. Right all the same {score.taken_and_right}.",
        f"Never sent: {score.never_sent}. Shown as a figure all the same {score.invented_by_the_sheet}.",
        f"Not yet come by the last day: {score.not_yet_come}.",
        f"The system's own loss is {score.lost_by_the_sheet + score.invented_by_the_sheet}: figures lost by the sheet and figures it made up.",
    ])
