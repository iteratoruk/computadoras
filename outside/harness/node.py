"""A factory node on the bench, with a teleprinter on its line. Outside the seal."""
import os
import re
import socket
import tempfile

from harness import mame

# Wall-clock seconds to wait for the emulator before calling the line dead.
PATIENCE = 30


class Silence(Exception):
    """Her printer printed nothing: the wait ran out, or the emulator ran out its ten minutes of line time."""


class Stopped(Silence):
    """The emulator ran out its ten minutes of line time. Her printer did not merely fall quiet."""


class Teleprinter:
    """The far end of the line. It deals in five-bit characters only."""

    def __init__(self, connection):
        self._connection = connection

    def type(self, character):
        if not 0 <= character < 32:
            raise ValueError("a teleprinter character has five bits")
        self._connection.sendall(bytes([character]))

    def read(self, patience=PATIENCE):
        """Return the next character her printer prints. Raises Silence if none comes in that many seconds."""
        self._connection.settimeout(patience)
        try:
            received = self._connection.recv(1)
        except TimeoutError:
            raise Silence("nothing was printed") from None
        if not received:
            raise Stopped("nothing more was printed before the emulator stopped")
        return received[0]

    def type_and_read(self, character):
        self.type(character)
        return self.read()


_S2_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "s2.lua")

# How the bench node's settings name what sits in a RAM seat. Seats in order: U17, U18, U19, U20.
_KINDS = {"4002-1": 0, "4002-2": 1, None: 2}


class Node:
    """Boots a node with the given PROMs in its sockets.

    machine is "banco", the node as Peter drew it, or "nodo", the rehearsal's.
    A socket given as None is left empty. seats says which kind of 4002 sits
    in each RAM seat of the bench node, or None for an empty seat. seconds
    is how long the emulator may run on the line before it gives up. probes
    asks the bench node's wiring to write down each change at its pins.
    """

    def __init__(self, machine, proms, seats=("4002-1",) * 4, seconds=mame.BACKSTOP_SECONDS, probes=False):
        self._seconds = seconds
        self._probes = probes
        self._machine = machine
        self._proms = proms
        self._seats = seats

    def __enter__(self):
        self._workdir = tempfile.TemporaryDirectory(prefix="nodo-")
        sockets = os.path.join(self._workdir.name, "roms", self._machine)
        os.makedirs(sockets)
        for number, prom in enumerate(self._proms):
            if prom is None:
                continue
            with open(os.path.join(sockets, f"prom{number}.bin"), "wb") as image:
                image.write(prom)
        if self._machine == "banco":
            self._seat_the_ram()

        listener = socket.socket()
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        listener.settimeout(PATIENCE)
        port = listener.getsockname()[1]
        self._process = mame.start(
            self._machine,
            rompath=os.path.join(self._workdir.name, "roms"),
            workdir=self._workdir.name,
            options=["-line", "teleprinter", "-bitbanger", f"socket.127.0.0.1:{port}", *self._the_rooms_hand()],
            seconds=self._seconds,
        )
        try:
            connection, _ = listener.accept()
        except TimeoutError:
            self._stop()
            raise RuntimeError("the node never came up:\n" + self._output) from None
        finally:
            listener.close()
        connection.settimeout(PATIENCE)
        self._connection = connection
        self.teleprinter = Teleprinter(connection)
        return self

    def _the_rooms_hand(self):
        """The bench node has a hand switch, and MAME's own scripting moves it for the room."""
        if self._machine != "banco":
            return []
        # The wiring writes its probes to MAME's log. There is a log only when the room asks for one.
        return ["-autoboot_script", _S2_SCRIPT, "-autoboot_delay", "0", *(["-log"] if self._probes else [])]

    def probed(self, pin):
        """Each change at one pin so far, as (seconds since switch-on, level). Only if the node was started with probes."""
        if not self._probes:
            raise RuntimeError("this node was started with no probes")
        changes = []
        with open(os.path.join(self._workdir.name, "error.log"), encoding="utf-8", errors="replace") as log:
            for line in log:
                found = re.search(r"probe: (.+): ([01]) at ([0-9.]+)\s*$", line)
                if found and found.group(1) == pin:
                    changes.append((float(found.group(3)), int(found.group(2))))
        return changes

    def move_s2(self, to):
        """Move the hand switch of sheet 3: to "her machine", or to "the line terminals", which have nothing on them."""
        if to not in ("her machine", "the line terminals"):
            raise ValueError(f"S2 has no position {to!r}")
        resting = os.path.join(self._workdir.name, "s2.new")
        with open(resting, "w", encoding="ascii") as paper:
            paper.write(to + "\n")
        os.replace(resting, os.path.join(self._workdir.name, "s2"))

    def _seat_the_ram(self):
        """Write the machine's settings file, which MAME reads before the first reset."""
        fields = "".join(
            f'<port tag=":SEATS" type="CONFIG" mask="{3 << seat * 2}" defvalue="0" value="{_KINDS[kind] << seat * 2}" />'
            for seat, kind in enumerate(self._seats)
        )
        os.makedirs(os.path.join(self._workdir.name, "cfg"))
        with open(os.path.join(self._workdir.name, "cfg", "banco.cfg"), "w", encoding="ascii") as settings:
            settings.write(f'<?xml version="1.0"?>\n<mameconfig version="10"><system name="banco"><input>{fields}</input></system></mameconfig>\n')

    @property
    def pid(self):
        """The emulator process that is this node, for the room's own accounts."""
        return self._process.pid

    def __exit__(self, *exc):
        self._connection.close()
        self._stop()
        return False

    def _stop(self):
        # The pinned MAME, run with no screen, does not stop on a polite signal.
        self._process.kill()
        self._output, _ = self._process.communicate(timeout=PATIENCE)
        self._workdir.cleanup()
