"""A factory node on the bench, with a teleprinter on its line. Outside the seal."""
import os
import socket
import tempfile

from harness import mame

# Wall-clock seconds to wait for the emulator before calling the line dead.
PATIENCE = 30


class Teleprinter:
    """The far end of the line. It deals in five-bit characters only."""

    def __init__(self, connection):
        self._connection = connection

    def type(self, character):
        if not 0 <= character < 32:
            raise ValueError("a teleprinter character has five bits")
        self._connection.sendall(bytes([character]))

    def read(self):
        """Return the next character the node prints."""
        received = self._connection.recv(1)
        if not received:
            raise ConnectionError("the line went dead")
        return received[0]

    def type_and_read(self, character):
        self.type(character)
        return self.read()


class Node:
    """Boots a node with the given PROMs in its sockets."""

    def __init__(self, proms):
        self._proms = proms

    def __enter__(self):
        self._workdir = tempfile.TemporaryDirectory(prefix="nodo-")
        sockets = os.path.join(self._workdir.name, "roms", "nodo")
        os.makedirs(sockets)
        for number, prom in enumerate(self._proms):
            with open(os.path.join(sockets, f"prom{number}.bin"), "wb") as image:
                image.write(prom)

        listener = socket.socket()
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        listener.settimeout(PATIENCE)
        port = listener.getsockname()[1]
        self._process = mame.start(
            "nodo",
            rompath=os.path.join(self._workdir.name, "roms"),
            workdir=self._workdir.name,
            options=["-line", "teleprinter", "-bitbanger", f"socket.127.0.0.1:{port}"],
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
