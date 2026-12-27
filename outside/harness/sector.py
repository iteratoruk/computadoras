"""The sector machine's stand-in, started so that a run replays exactly. Outside the seal.

Open SIMH's PDP-8 at the pin, never edited. It is a PDP-8/E, a parallel machine.
The room makes it the least machine it will be: 4,096 words, no extended
arithmetic, a teleprinter, and nothing else switched on.

A run replays because nothing in it comes from the host.
  No key is typed at it. Each key is put into the keyboard's buffer while the
  machine is stopped at a count of instructions.
  It is started with an empty environment, in an empty folder, with no terminal.
  Core and the registers are cleared first: the simulator measures the host's
  speed by running a program in the machine, and leaves it there.
  A program that asks the clock is refused. The simulator's clock cannot be
  taken out, and it ticks by the host's time.

And it refuses what a PDP-8/S did not have: outside/catalogue/sector.toml.

It runs a program of the room's own, or FOCAL from the maker's tape. The tape is
fetched by outside/emulators/build, checked against the hash in its pin, and
never committed.

It has no times. A run is priced instead: every word executed is counted, and
each count is charged at the maker's time for a PDP-8/S, from the same record.
Counting is asked for, because it more than doubles the time a run takes here.
"""
import os
import re
import subprocess
import tempfile
import tomllib
from dataclasses import dataclass
from decimal import Decimal

_HERE = os.path.dirname(os.path.abspath(__file__))
BINARY = os.path.join(_HERE, "..", "emulators", "opensimh", "BIN", "pdp8")
_RECORD = os.path.join(_HERE, "..", "catalogue", "sector.toml")
# FOCAL, 1969: the maker's binary tape DEC-08-AJAE-PB. Its pin is outside/emulators/focal.pin.
FOCAL = os.path.join(_HERE, "..", "emulators", "focal", "dec-08-ajae-pb.bin")

WORDS = 4096
START = 0o200
# The clock's instructions. Whether its flag is up depends on the host.
_CLOCK = range(0o6130, 0o6140)
_OF_THE_CLOCK = "the simulator's clock ticks by the host's time, so a run that asks it does not replay"
# What the simulator would otherwise switch on. The clock, the teleprinter and the tape reader and punch cannot be switched off.
_SWITCHED_OFF = ("tsc", "fpp", "ttix", "ttox", "lpt", "rk", "rl", "rx", "df", "rf", "dt", "td", "mt", "ct")
_STOPPED_AND_REFUSED = 3
_RAN_TOO_LONG = 4
_GIVES_UP_AFTER_SECONDS = 300
# FOCAL prints this when it is ready for a line. The run goes on a little after it, until FOCAL is waiting for a key.
_PROMPT = "*"
_SETTLES_IN = 20000
_RETURN = 0o15
# A counted stop counts down from here and never comes to 0: no run is let go on so long.
_COUNTS_DOWN_FROM = 2_000_000_000
_ION = 0o6001


class Refused(Exception):
    """The program came to a word the room's sector machine does not obey."""

    def __init__(self, word, at, why):
        super().__init__(f"refused: {word:04o} at {at:04o}. {why}")
        self.word, self.at, self.why = word, at, why


@dataclass(frozen=True)
class Run:
    printed: bytes
    at_each_key: tuple
    instructions: int
    pc: int
    ac: int
    link: int
    core: tuple
    # Only in a counted run. How often each of the 4,096 words was executed, by the word and not by where it lay.
    tally: tuple = None
    # Only in a counted run. How often the machine took an instruction from location 1, where an interrupt sends it.
    fetched_from_one: int = None


@dataclass(frozen=True)
class Price:
    """What a counted run costs on the serial machine. The times are the maker's, in outside/catalogue/sector.toml."""
    microseconds: Decimal
    instructions: int
    interrupts: int
    # Executions the word alone could not place: charged as indirect, and 18 microseconds more each if through an auto-index.
    not_told: int

    @property
    def seconds(self):
        return self.microseconds / 1_000_000


def refused_words():
    """Every word the machine refuses, with why: the clock's, and what an 8/S did not have."""
    why = {word: _OF_THE_CLOCK for word in _CLOCK}
    with open(_RECORD, "rb") as record:
        entries = tomllib.load(record)["refused"]
    for entry in entries:
        for word in range(WORDS):
            if any(word & match["mask"] == match["value"] for match in entry["matches"]):
                why.setdefault(word, f"A PDP-8/S did not have it: {entry['what']}. {entry['on_8s']}")
    return why


def _times():
    """The serial machine's microseconds for each word, and for an interrupt. A word the record gives no time has None.

    Direct, indirect and auto-index are told from the word. Bit 3 is the
    indirect bit. An auto-index is an indirect reference through locations 10
    to 17, and a word names one of those for certain only when its page bit is
    0 and its address is 10 to 17.
    """
    with open(_RECORD, "rb") as record:
        entries = tomllib.load(record, parse_float=Decimal)
    of_each = [None] * WORDS
    for entry in entries["time"]:
        for word in range(WORDS):
            if not any(word & match["mask"] == match["value"] for match in entry["matches"]):
                continue
            if "microseconds" in entry:
                of_each[word] = Decimal(entry["microseconds"])
            elif not word & 0o400:
                of_each[word] = Decimal(entry["direct"])
            elif not word & 0o200 and 0o10 <= word & 0o177 <= 0o17:
                of_each[word] = Decimal(entry["auto_index"])
            else:
                of_each[word] = Decimal(entry["indirect"])
    return of_each, Decimal(entries["interrupt"]["microseconds"])


def _may_be_an_auto_index(word):
    """An indirect reference to this page's 10 to 17. Executed in page 0 it goes through an auto-index. Elsewhere it does not."""
    return word < 0o6000 and word & 0o600 == 0o600 and 0o10 <= word & 0o177 <= 0o17


def price(seen):
    """The serial machine's time for a counted run: each word's count at the maker's time for a PDP-8/S.

    What it charges is what the stand-in executed. Four things it cannot see.

    An interrupt is not an instruction, and the simulator keeps no count of
    them. An interrupt sends the machine to location 1, so the fetches from
    location 1 are counted. A program can go there of its own accord. It can
    be interrupted only after ION, and each interrupt switches interrupts off.
    So the charge is for the fetches from 1 or the executions of ION, whichever
    is fewer. That is the most interrupts there can have been. A program that
    goes to 1 by itself, and also executes ION as often, is overcharged.

    The tally is by word and not by where the word lay. A word that names
    locations 10 to 17 of its own page, indirectly, goes through an auto-index
    only when it is executed in page 0. The tally cannot tell. Each is charged
    as plain indirect and counted in not_told. Each that did auto-index took
    18 microseconds more.

    The stand-in is not an 8/S. Where the two would execute different
    instructions the charge is for the stand-in's. An 8/S skips at SMP, 6101,
    when there is no parity error. The stand-in has no parity and does not.

    The time a program spends waiting on a device is as many instructions as
    the stand-in's device takes, at these times. It is not the device's time.
    And the wait for each key is the count of instructions the caller gave. It
    is nobody's typing.
    """
    if seen.tally is None:
        raise ValueError("the run was not counted: ask for it with counted=True")
    of_each, of_an_interrupt = _times()
    for word, count in enumerate(seen.tally):
        if count and of_each[word] is None:
            raise RuntimeError(f"{word:04o} was executed {count} times and the record gives it no time")
    interrupts = min(seen.fetched_from_one, seen.tally[_ION])
    microseconds = sum(count * of_each[word] for word, count in enumerate(seen.tally) if count)
    not_told = sum(count for word, count in enumerate(seen.tally) if _may_be_an_auto_index(word))
    return Price(microseconds + interrupts * of_an_interrupt, sum(seen.tally), interrupts, not_told)


def _script(loading, typing, refused, counted):
    lines = ["set on", "on error goto stopped", "on runtime goto ran_too_long", "on step ignore",
             "set cpu 4k", "set cpu noeae", "set cpu noidle", "set nothrottle"]
    lines += [f"set {device} disabled" for device in _SWITCHED_OFF]
    lines += ["deposit 0-7777 0"]
    lines += [f"deposit {register} 0" for register in ("pc", "ac", "l", "mq", "sr")]
    lines += [f"deposit {device} time 100" for device in ("tti", "tto", "ptr", "ptp")]
    if counted:
        # A counted stop on every word, in two halves because one range over the whole of memory is refused,
        # and one on location 1. The refusals come after them, and take the place of the counted stop on each refused word.
        lines += [f"break -i 0-3777[{_COUNTS_DOWN_FROM}]", f"break -i 4000-7777[{_COUNTS_DOWN_FROM}]",
                  f"break -e 1[{_COUNTS_DOWN_FROM}]"]
    lines += [f"break -i {word:o}" for word in sorted(refused)]
    lines += loading + [f"deposit pc {START:o}"] + typing
    lines += ["show @COUNTS break"] if counted else []
    lines += ["show @END time", "examine @END pc,ac,l", "examine @CORE 0-7777", "exit 0",
              ":stopped", "show @END time", "examine @END pc,ac,l", "examine @CORE 0-7777",
              f"exit {_STOPPED_AND_REFUSED}",
              ":ran_too_long", f"exit {_RAN_TOO_LONG}"]
    return "\n".join(lines) + "\n"


def _key(key):
    """Put one key into the keyboard's buffer and raise its flag. Never while a key is still unread."""
    return ["show @TIMES time", "assert tti done==0", f"deposit tti buf {key | 0o200:o}", "deposit tti done 1"]


def _numbers(text, name, base):
    return [int(found, base) for found in re.findall(rf"^{name}:\s+(\d+)\s*$", text, re.MULTILINE)]


def _read(folder, name):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        return ""
    with open(path) as written:
        return written.read()


def _counts(shown, refused):
    """What the counted stops had counted: the tally by word, and the fetches from location 1."""
    left = {"I": {}, "E": {}}
    for at, kind, count in re.findall(r"^([0-7]+):\t([EI])(?:\[(\d+)\])?$", shown, re.MULTILINE):
        left[kind][int(at, 8)] = int(count) if count else None
    if len(left["I"]) != WORDS or list(left["E"]) != [1]:
        raise RuntimeError(f"the simulator showed {len(left['I'])} counts of words and counts of fetches at {sorted(left['E'])}")
    ran_out = [word for word, count in left["I"].items() if count is None and word not in refused]
    if ran_out or left["E"][1] is None:
        raise RuntimeError(f"a count ran out: {[f'{word:04o}' for word in ran_out]}")
    tally = tuple(0 if left["I"][word] is None else _COUNTS_DOWN_FROM - left["I"][word] for word in range(WORDS))
    return tally, _COUNTS_DOWN_FROM - left["E"][1]


def run(program, keys=b"", instructions_between_keys=20000, counted=False):
    """Load the program at 200, start it there, and put each key in after that many instructions.

    A counted run also holds how often each word was executed, for price().
    """
    loading = [f"deposit {START + offset:o} {word:o}" for offset, word in enumerate(program)]
    typing = [f"step -q {instructions_between_keys}"]
    for key in keys:
        typing += _key(key) + [f"step -q {instructions_between_keys}"]
    return _run(loading, typing, counted)


def focal(lines, instructions_between_keys=20000, gives_up_after_instructions=200_000_000, counted=False):
    """Load FOCAL from the maker's tape, start it at 200, and type each line at it with RETURN.

    FOCAL is run to its prompt before the first key. Each key goes in after that
    many instructions. After RETURN it is run until it next prints its prompt,
    however long the line takes, and so the count at the next key is FOCAL's own.
    A run that has not come to the prompt after gives_up_after_instructions is stopped.

    The prompt is a single * and nothing else tells it. A line that makes FOCAL
    print a * of its own is taken for the prompt, and the next line goes in early.
    """
    if not os.path.exists(FOCAL):
        raise FileNotFoundError("FOCAL's tape is not fetched: run outside/emulators/build")
    to_the_prompt = [f'expect haltafter={_SETTLES_IN} "{_PROMPT}"', "go"]
    loading = [f"load {os.path.abspath(FOCAL)}"]
    typing = [f"runlimit {gives_up_after_instructions} instructions"] + to_the_prompt
    for line in lines:
        for key in line.encode("ascii"):
            typing += _key(key) + [f"step -q {instructions_between_keys}"]
        typing += _key(_RETURN) + to_the_prompt
    return _run(loading, typing, counted)


def _run(loading, typing, counted):
    if not os.path.exists(BINARY):
        raise FileNotFoundError("the pinned Open SIMH is not built: run outside/emulators/build")
    refused = refused_words()
    with tempfile.TemporaryDirectory() as folder:
        # The simulator obeys a simh.ini it finds where it starts. It starts in a folder of its own, kept empty.
        machine = os.path.join(folder, "machine")
        os.mkdir(machine)
        script = os.path.join(folder, "run.ini")
        with open(script, "w") as written:
            written.write(_script(loading, typing, refused, counted))
        done = subprocess.run(
            [BINARY, "-q", script], cwd=machine, env={}, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=_GIVES_UP_AFTER_SECONDS,
        )
        end = _read(machine, "END")
        core = tuple(int(word, 8) for word in re.findall(r"^[0-7]+:\s+([0-7]{4})\s*$", _read(machine, "CORE"), re.MULTILINE))
        at_each_key = tuple(_numbers(_read(machine, "TIMES"), "Time", 10))
        shown = _read(machine, "COUNTS")
    if done.returncode == _RAN_TOO_LONG:
        raise RuntimeError(f"the run was stopped for going on too long. It had printed {done.stdout!r}")
    if len(core) != WORDS or not end:
        raise RuntimeError(f"the simulator did not finish: status {done.returncode}, {done.stdout!r} {done.stderr!r}")
    (instructions,), (pc,), (ac,), (link,) = (_numbers(end, name, base) for name, base in (("Time", 10), ("PC", 8), ("AC", 8), ("L", 8)))
    if done.returncode == _STOPPED_AND_REFUSED:
        if core[pc] in refused:
            raise Refused(core[pc], pc, refused[core[pc]])
        raise RuntimeError(f"the simulator stopped at {pc:04o} after {instructions} instructions: {done.stdout!r}")
    if done.returncode != 0:
        raise RuntimeError(f"the simulator ended with status {done.returncode}: {done.stdout!r} {done.stderr!r}")
    tally, fetched_from_one = _counts(shown, refused) if counted else (None, None)
    return Run(done.stdout, at_each_key, instructions, pc, ac, link, core, tally, fetched_from_one)
