"""The PROM programmer. Outside the seal.

It copies the byte column of a hand-assembled listing into PROM images.
It does not assemble: it never reads the mnemonics.

A listing line that carries bytes looks like this:

    00C: 19 0F |       JCN TN,RXS    ; a comment

Everything to the right of the bar is ignored. Cells that the listing does
not fill are left as the parts catalogue says an erased cell of that PROM
reads to the processor.
"""
import re

from harness import catalogue

PROM_BYTES = 256
SOCKETS = 4

_LINE = re.compile(r"^([0-9A-F]{3}):((?: [0-9A-F]{2})+) +\|")


def burn(listing, prom, behind, week):
    """Return the PROMs the listing fills, lowest address first.

    prom is the catalogue's name for the part. behind is the catalogue's name
    for what stands between it and the processor's bus. week is the week of
    the campaign: the catalogue refuses a part before its first week on sale.
    """
    erased = catalogue.erased(prom, behind, week)
    cells = {}
    with open(listing, encoding="ascii") as lines:
        for number, line in enumerate(lines, 1):
            found = _LINE.match(line)
            if not found:
                if "|" in line and not line.lstrip().startswith(";"):
                    raise ValueError(f"{listing}:{number}: cannot read the byte column")
                continue
            address = int(found.group(1), 16)
            for value in found.group(2).split():
                if address in cells:
                    raise ValueError(f"{listing}:{number}: address {address:03X} is filled twice")
                cells[address] = int(value, 16)
                address += 1
    if not cells:
        raise ValueError(f"{listing}: no bytes found")
    needed = max(cells) // PROM_BYTES + 1
    if needed > SOCKETS:
        raise ValueError(f"{listing}: needs {needed} PROMs and the node has {SOCKETS} sockets")
    return [
        bytes(cells.get(socket * PROM_BYTES + offset, erased) for offset in range(PROM_BYTES))
        for socket in range(needed)
    ]
