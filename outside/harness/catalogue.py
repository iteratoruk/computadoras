"""The parts catalogue, as the harness reads it. Outside the seal."""
import os
import tomllib

_PROMS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "catalogue", "proms.toml")


def _entry(kind, name):
    with open(_PROMS, "rb") as record:
        catalogue = tomllib.load(record)
    if name not in catalogue[kind]:
        raise LookupError(f"{name} is not in the parts catalogue")
    return catalogue[kind][name]


def erased(prom, behind):
    """The byte the processor reads from a cell of this PROM that nobody programmed."""
    high_reads_as = _entry("behind", behind)["high_reads_as"]
    pins_high = _entry("prom", prom)["erased_pins"] == "high"
    bit = high_reads_as if pins_high else 1 - high_reads_as
    return 0xFF if bit else 0x00
