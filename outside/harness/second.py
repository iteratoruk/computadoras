"""The second emulator, with the bench loop wired round it. Outside the seal.

inside4004 by Patrick LeBoutillier models the 4004, the 4001 and the 4002 as
chips on a bus, one clock period at a time. Its 4004 and its 4002 are used here. It is fetched by
outside/emulators/build and nothing in it is edited. This file is the room's
wiring for it, and the room's teleprinter:

    Store   Sheets 2 and 5. Four PROM sockets, and no 4001: the node has
            none. The room's store latches the address in three steps and
            sends the byte in two, as sheet 2 does. An empty socket reads as
            00, and so does a chip number above 3. The second emulator's own
            4001 is not used: it takes the second byte of a two-byte
            instruction for an I/O instruction when that byte begins 1110,
            and stops with an error. The finding is in FOUNDING.md.
    RAM     Four 4002-1s as on sheet 5: two on each command line.
    Loop    Sheet 3. The loop is at mark only while her keyboard contact and
            the node's key are closed and S2 stands at her machine. TEST is 1
            while the loop is at space. The key is bit 0 of the port of the
            first RAM chip.
    Time    One machine cycle is eight clock periods: 12.8 microseconds at
            625 kHz. One bit at 50 baud is 1,562.5 cycles.

The teleprinter here is the room's own, counted in machine cycles: a keyboard
that sends a start, five bits and a stop of a bit and a half, and a printer
that looks at the middle of each bit. It is not MAME's.
"""
import os
import sys

from harness import teleprinter
from harness.trial import AT_ONCE, MainsOff, Seen, _S2

TREE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "emulators", "inside4004")
CYCLES_A_BIT = 1562.5
# Bits with nothing changing in the loop before the room calls her printer quiet.
QUIET_BITS = 100


def _chips():
    if not os.path.isdir(TREE):
        raise FileNotFoundError("the second emulator is not fetched: run outside/emulators/build")
    if TREE not in sys.path:
        sys.path.insert(0, TREE)
    # Its machine reads the command line when it is made. It is given one of its own shape.
    kept, sys.argv = sys.argv, ["second", os.devnull]
    try:
        import MCS4
        import chips.i4002 as i4002
        import chips.modules.timing as timing
        import hdl
        return MCS4.MCS4(), i4002, timing, hdl
    finally:
        sys.argv = kept


def _store(timing, clock, sync, data, command, cells):
    """Four PROM sockets on the bus, as sheet 2 puts them there: the room's wiring, on the emulator's own clock."""
    step = timing.timing(clock, sync)
    address = {"low": 0, "high": 0, "chip": 0}

    @timing.A12clk1
    def _():
        address["low"] = data.v

    @timing.A22clk1
    def _():
        address["high"] = data.v

    @timing.A32clk1
    def _():
        if command.v:
            address["chip"] = data.v

    def cell():
        where = address["chip"] << 8 | address["high"] << 4 | address["low"]
        return cells[where] if where < len(cells) else 0

    @timing.M12clk1
    def _():
        data.v = cell() >> 4

    @timing.M22clk1
    def _():
        data.v = cell() & 0xF

    @timing.X12clk1
    def _():
        data.v = None

    return step


class Bench:
    """The node on the second emulator, her machine in its loop, and a count of machine cycles."""

    def __init__(self, proms):
        machine, i4002, timing, hdl = _chips()
        self._clock = machine.clock
        self._test = machine.test
        sync = machine.CPU.sync
        cells = b"".join(
            proms[number] if number < len(proms) and proms[number] is not None else bytes(256) for number in range(4)
        )
        self._store = _store(timing, machine.clock, sync, machine.data, machine.cm_rom, cells)
        rams = [
            i4002.i4002(line, chip, machine.clock, sync, machine.data, machine.cm_ram.pwire(line))
            for line in (0, 1) for chip in (0, 1)
        ]
        self._key = rams[0].output.pwire(0)

        bench = self

        class KeyWatch(hdl.sensor):
            def always(self):
                bench._loop_changed()

        KeyWatch(self._key)

        self.cycle = 0
        self._keyboard_closed = True
        self._to_the_line = False
        self._mark = True
        self._changed_at = 0
        self._sending = []          # (cycle, contact closed) still to come from her keyboard
        self._free_at = 0           # when her keyboard can begin another character
        self._receiving = None      # (cycle of the start, bits taken so far)
        self._wait_for_mark = False
        self.printed = []
        self._loop_changed()

    def _loop_changed(self):
        mark = self._key.v == 0 and self._keyboard_closed and not self._to_the_line
        self._test.v = 0 if mark else 1
        if mark != self._mark:
            self._mark = mark
            self._changed_at = self.cycle
            if mark:
                self._wait_for_mark = False
            elif self._receiving is None and not self._wait_for_mark:
                self._receiving = (self.cycle, [])

    def strike(self, character):
        """Her keyboard sends one character, as soon as the one before it has had its stop."""
        begins = max(self.cycle + 1, self._free_at)
        edges = [(begins, False)]
        for bit in range(5):
            edges.append((begins + round((1 + bit) * CYCLES_A_BIT), bool(character >> bit & 1)))
        edges.append((begins + round(6 * CYCLES_A_BIT), True))
        self._sending.extend(edges)
        self._free_at = begins + round(7.5 * CYCLES_A_BIT)

    def move_s2(self, to_the_line):
        self._to_the_line = to_the_line
        self._loop_changed()

    def _step(self):
        for _ in range(8):
            self._clock.tick()
        self.cycle += 1
        while self._sending and self._sending[0][0] <= self.cycle:
            _, self._keyboard_closed = self._sending.pop(0)
            self._loop_changed()
        if self._receiving is not None:
            began, bits = self._receiving
            if not bits and self._mark and self.cycle - began == round(0.5 * CYCLES_A_BIT):
                self._receiving = None      # no start after all
            elif len(bits) < 5 and self.cycle - began == round((1.5 + len(bits)) * CYCLES_A_BIT):
                bits.append(self._mark)
            elif len(bits) == 5 and self.cycle - began == round(6.5 * CYCLES_A_BIT):
                self.printed.append(sum(1 << place for place, bit in enumerate(bits) if bit))
                self._changed_at = self.cycle
                self._receiving = None
                self._wait_for_mark = not self._mark

    def run_until_quiet(self, quiet_bits):
        """Run until nothing has changed in the loop for that long, and give what was printed meanwhile."""
        before = len(self.printed)
        quiet = round(quiet_bits * CYCLES_A_BIT)
        while self._sending or self._receiving is not None or self.cycle - self._changed_at < quiet:
            self._step()
        return self.printed[before:]


def trial(proms, keys, case="letters", quiet_bits=QUIET_BITS):
    """The same trial as harness.trial makes on the first emulator, made on the second."""
    bench = Bench(proms)
    printed, now = [bench.run_until_quiet(quiet_bits)], case
    for place, name in enumerate(keys):
        if name == AT_ONCE:
            printed.append([])
            continue
        if name == "<mains off at the wall>":
            bench = None
            printed.append([])
            continue
        if name == "<mains on at the wall>":
            # A node that wakes is a new one: nothing of the old is carried over.
            bench = bench or Bench(proms)
            printed.append(bench.run_until_quiet(quiet_bits))
            continue
        if bench is None:
            raise MainsOff(f"{name} was asked for with the mains off")
        if name in _S2:
            bench.move_s2(_S2[name] == "the line terminals")
        else:
            character = teleprinter.key(name, now)
            bench.strike(character)
            now = teleprinter.case_after(character, now)
        hurried = keys[place + 1:place + 2] == [AT_ONCE]
        printed.append([] if hurried else bench.run_until_quiet(quiet_bits))
    return Seen(printed, case)
