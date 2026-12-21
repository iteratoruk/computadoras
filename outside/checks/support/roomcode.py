"""The room's own programs for the 4004, and a small assembler for them. Outside the seal.

These programs prove the wiring of the room's node. None of them is Peter's
and none does his job: they print no character and take none in. They put
the line to space for a counted time, and the room reads how long.

The assembler is from the future. It is never used on anything of Peter's:
his listings are assembled by hand, and the PROM programmer copies their bytes.
"""
import re

from harness import catalogue

_ONE_BYTE = {
    "NOP": 0x00, "WRM": 0xE0, "WMP": 0xE1, "RDM": 0xE9, "CLB": 0xF0, "CLC": 0xF1,
    "IAC": 0xF2, "CMA": 0xF4, "DCL": 0xFD,
}
_WITH_REGISTER = {"INC": 0x60, "ADD": 0x80, "SUB": 0x90, "LD": 0xA0, "XCH": 0xB0}
_CONDITIONS = {"TZ": 0x1, "TN": 0x9, "AZ": 0x4, "AN": 0xC}


def _number(word):
    return int(word[1:], 16) if word.startswith("$") else int(word)


def assemble(text):
    """Return {address: byte} for a program. Two passes: labels, then bytes."""
    lines = []
    for raw in text.splitlines():
        line = raw.split(";")[0].strip()
        if line:
            lines.append(line)
    labels, cells = {}, {}
    for final in (False, True):
        address = 0
        for line in lines:
            found = re.match(r"^(?:(\w+):)?\s*(\w+)?\s*(.*)$", line)
            label, mnemonic, rest = found.group(1), found.group(2), found.group(3)
            if label and not final:
                labels[label] = address
            if not mnemonic:
                continue
            args = [arg.strip() for arg in rest.split(",")] if rest else []

            def target(word):
                return labels.get(word, 0) if not final or word in labels else _number(word)

            if mnemonic == "ORG":
                address = _number(args[0])
                continue
            if mnemonic in _ONE_BYTE:
                code = [_ONE_BYTE[mnemonic]]
            elif mnemonic in _WITH_REGISTER:
                code = [_WITH_REGISTER[mnemonic] | int(args[0][1:])]
            elif mnemonic == "LDM":
                code = [0xD0 | _number(args[0])]
            elif mnemonic == "BBL":
                code = [0xC0 | _number(args[0])]
            elif mnemonic == "FIM":
                code = [0x20 | int(args[0][1:]) << 1, _number(args[1])]
            elif mnemonic == "FIN":
                code = [0x30 | int(args[0][1:]) << 1]
            elif mnemonic == "SRC":
                code = [0x21 | int(args[0][1:]) << 1]
            elif mnemonic in ("JUN", "JMS"):
                to = target(args[0])
                code = [(0x40 if mnemonic == "JUN" else 0x50) | to >> 8, to & 0xFF]
            elif mnemonic == "JCN":
                to = target(args[1])
                if final and to >> 8 != (address + 1) >> 8:
                    raise ValueError(f"{line}: the jump leaves its page")
                code = [0x10 | _CONDITIONS[args[0]], to & 0xFF]
            elif mnemonic == "ISZ":
                to = target(args[1])
                if final and to >> 8 != (address + 1) >> 8:
                    raise ValueError(f"{line}: the jump leaves its page")
                code = [0x70 | int(args[0][1:]), to & 0xFF]
            else:
                raise ValueError(f"{line}: not an instruction this assembler knows")
            for byte in code:
                if final:
                    if address in cells:
                        raise ValueError(f"{line}: address {address:03X} is filled twice")
                    cells[address] = byte
                address += 1
    return cells


def proms(text, week=1):
    """The four sockets for a program: a 1702 for each socket the program touches, None for an empty one."""
    cells = assemble(text)
    erased = catalogue.erased("1702", "ttl", week)
    sockets = []
    for socket in range(4):
        mine = {address & 0xFF: byte for address, byte in cells.items() if address >> 8 == socket}
        sockets.append(bytes(mine.get(cell, erased) for cell in range(256)) if mine else None)
    return sockets


# One bit at 50 baud is 20 ms. At 625 kHz a machine cycle is 12.8 microseconds,
# so a bit is 1,562.5 cycles. BIT takes 1,555 from call to return.
BIT = """
BIT:    FIM P2,$2B
        LDM 13
        XCH R3
DLY:    ISZ R5,DLY
        ISZ R4,DLY
        ISZ R3,DLY
        BBL 0
"""


def space_for(bits):
    """Put the line to space for that many bits by the program's own count, then back to mark."""
    return "        LDM 1\n        WMP\n" + "        JMS BIT\n" * bits + "        LDM 0\n        WMP\n"


def reads_as(bits):
    """What a 50 baud receiver makes of a space that many bits long: a start, then the rest as data."""
    return (0x1F << (bits - 1)) & 0x1F
