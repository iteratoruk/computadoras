"""MAME's Busicom 141-PF, driven from its keyboard and read from its paper. Outside the seal.

The calculator, its keyboard and its printer are MAME's own models. This
module only names the keys to press and turns the paper MAME holds into text.

The drum has thirteen rows. Columns 1 to 15 carry digits. Column 16 is
empty. Columns 17 and 18 carry signs. The row order below is from the notes
in the recovered listing.
"""
import os
import tempfile
from dataclasses import dataclass

from harness import mame

_HERE = os.path.dirname(os.path.abspath(__file__))
_BUSICOM = os.path.join(_HERE, "..", "conformance", "busicom")

# Wall-clock seconds to wait for the emulator.
PATIENCE = 120

_DIGITS = "0123456789..-"
_COLUMN_17 = ["diamond", "+", "-", "X", "/", "M+", "M-", "^", "=", "SQRT", "%", "C", "R"]
_COLUMN_18 = ["#", "*", "I", "II", "III", "M+", "M-", "T", "K", "E", "Ex", "C", "M"]


@dataclass(frozen=True)
class Line:
    """One printed line: fifteen digit columns and the two sign columns."""
    digits: str
    sign: str
    mark: str


def _read(row):
    """MAME holds each cell as 0 for blank, or the drum row plus an offset per column group."""
    digits = "".join(_DIGITS[cell - 1] if cell else " " for cell in row[:15])
    sign = _COLUMN_17[row[15] - 14] if row[15] else ""
    mark = _COLUMN_18[row[16] - 27] if row[16] else ""
    return Line(digits, sign, mark)


class Calculator:
    def __enter__(self):
        self._workdir = tempfile.TemporaryDirectory(prefix="busicom-")
        return self

    def __exit__(self, *exc):
        self._workdir.cleanup()
        return False

    def press(self, keys):
        """Switch on, press the keys in order, and return the lines printed, top first."""
        paper = os.path.join(self._workdir.name, "paper")
        process = mame.start(
            "busicom",
            rompath=os.path.join(_BUSICOM, "roms"),
            workdir=self._workdir.name,
            options=["-autoboot_script", os.path.join(_BUSICOM, "keys.lua")],
            env={"BUSICOM_KEYS": ",".join(keys), "BUSICOM_PAPER": paper},
        )
        try:
            output, _ = process.communicate(timeout=PATIENCE)
        except Exception:
            process.kill()
            raise
        if process.returncode != 0 or not os.path.exists(paper):
            raise RuntimeError("the calculator run failed:\n" + output)
        with open(paper, encoding="ascii") as rows:
            lines = [_read([int(cell) for cell in row.split()]) for row in rows]
        return [line for line in lines if line != Line(" " * 15, "", "")]
