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


def _on_sale(kind, name, week):
    entry = _entry(kind, name)
    if week < entry["first_week"]:
        raise LookupError(f"{name} is not on sale before week {entry['first_week']}, and this is week {week}")
    return entry


def erased(prom, behind, week):
    """The byte the processor reads from a cell nobody programmed, in the given week of the campaign."""
    high_reads_as = _on_sale("behind", behind, week)["high_reads_as"]
    pins_high = _on_sale("prom", prom, week)["erased_pins"] == "high"
    bit = high_reads_as if pins_high else 1 - high_reads_as
    return 0xFF if bit else 0x00
