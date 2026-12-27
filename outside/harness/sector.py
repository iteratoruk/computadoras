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
"""
import os
import re
import subprocess
import tempfile
import tomllib
from dataclasses import dataclass

_HERE = os.path.dirname(os.path.abspath(__file__))
BINARY = os.path.join(_HERE, "..", "emulators", "opensimh", "BIN", "pdp8")
_RECORD = os.path.join(_HERE, "..", "catalogue", "sector.toml")

WORDS = 4096
START = 0o200
# The clock's instructions. Whether its flag is up depends on the host.
_CLOCK = range(0o6130, 0o6140)
_OF_THE_CLOCK = "the simulator's clock ticks by the host's time, so a run that asks it does not replay"
# What the simulator would otherwise switch on. The clock, the teleprinter and the tape reader and punch cannot be switched off.
_SWITCHED_OFF = ("tsc", "fpp", "ttix", "ttox", "lpt", "rk", "rl", "rx", "df", "rf", "dt", "td", "mt", "ct")
_STOPPED_AND_REFUSED = 3
_GIVES_UP_AFTER_SECONDS = 300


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


def _script(program, keys, instructions_between_keys, refused):
    lines = ["set on", "on error goto stopped", "on step ignore",
             "set cpu 4k", "set cpu noeae", "set cpu noidle", "set nothrottle"]
    lines += [f"set {device} disabled" for device in _SWITCHED_OFF]
    lines += ["deposit 0-7777 0"]
    lines += [f"deposit {register} 0" for register in ("pc", "ac", "l", "mq", "sr")]
    lines += [f"deposit {device} time 100" for device in ("tti", "tto", "ptr", "ptp")]
    lines += [f"break -i {word:o}" for word in sorted(refused)]
    lines += [f"deposit {START + offset:o} {word:o}" for offset, word in enumerate(program)]
    lines += [f"deposit pc {START:o}", f"step -q {instructions_between_keys}"]
    for key in keys:
        lines += ["show @TIMES time", "assert tti done==0",
                  f"deposit tti buf {key | 0o200:o}", "deposit tti done 1",
                  f"step -q {instructions_between_keys}"]
    lines += ["show @END time", "examine @END pc,ac,l", "examine @CORE 0-7777", "exit 0",
              ":stopped", "show @END time", "examine @END pc,ac,l", "examine @CORE 0-7777",
              f"exit {_STOPPED_AND_REFUSED}"]
    return "\n".join(lines) + "\n"


def _numbers(text, name, base):
    return [int(found, base) for found in re.findall(rf"^{name}:\s+(\d+)\s*$", text, re.MULTILINE)]


def _read(folder, name):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        return ""
    with open(path) as written:
        return written.read()


def run(program, keys=b"", instructions_between_keys=20000):
    """Load the program at 200, start it there, and put each key in after that many instructions."""
    if not os.path.exists(BINARY):
        raise FileNotFoundError("the pinned Open SIMH is not built: run outside/emulators/build")
    refused = refused_words()
    with tempfile.TemporaryDirectory() as folder:
        # The simulator obeys a simh.ini it finds where it starts. It starts in a folder of its own, kept empty.
        machine = os.path.join(folder, "machine")
        os.mkdir(machine)
        script = os.path.join(folder, "run.ini")
        with open(script, "w") as written:
            written.write(_script(program, keys, instructions_between_keys, refused))
        done = subprocess.run(
            [BINARY, "-q", script], cwd=machine, env={}, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=_GIVES_UP_AFTER_SECONDS,
        )
        end = _read(machine, "END")
        core = tuple(int(word, 8) for word in re.findall(r"^[0-7]+:\s+([0-7]{4})\s*$", _read(machine, "CORE"), re.MULTILINE))
        at_each_key = tuple(_numbers(_read(machine, "TIMES"), "Time", 10))
    if len(core) != WORDS or not end:
        raise RuntimeError(f"the simulator did not finish: status {done.returncode}, {done.stdout!r} {done.stderr!r}")
    (instructions,), (pc,), (ac,), (link,) = (_numbers(end, name, base) for name, base in (("Time", 10), ("PC", 8), ("AC", 8), ("L", 8)))
    if done.returncode == _STOPPED_AND_REFUSED:
        if core[pc] in refused:
            raise Refused(core[pc], pc, refused[core[pc]])
        raise RuntimeError(f"the simulator stopped at {pc:04o} after {instructions} instructions: {done.stdout!r}")
    if done.returncode != 0:
        raise RuntimeError(f"the simulator ended with status {done.returncode}: {done.stdout!r} {done.stderr!r}")
    return Run(done.stdout, at_each_key, instructions, pc, ac, link, core)
