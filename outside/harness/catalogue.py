"""The parts catalogue, as the harness reads it. Outside the seal."""
import os
import tomllib

_HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "catalogue")
_RECORDS = {"prom": "proms.toml", "behind": "proms.toml", "part": "parts.toml", "class": "parts.toml"}
_ORDERED_BY_NAME = ("prom", "part", "class")


def _record(kind):
    with open(os.path.join(_HERE, _RECORDS[kind]), "rb") as record:
        return tomllib.load(record)[kind]


def _entry(kind, name):
    entries = _record(kind)
    if name not in entries:
        raise LookupError(f"{name} is not in the parts catalogue")
    return entries[name]


def names():
    """Everything that can be ordered: the PROMs, the parts with a type number, and the classes."""
    return [name for kind in _ORDERED_BY_NAME for name in _record(kind)]


def classes():
    """The classes: passives and hardware, which have no type number."""
    return list(_record("class"))


def first_week(name):
    """The first week of the campaign in which the part is on sale."""
    for kind in _ORDERED_BY_NAME:
        if name in _record(kind):
            return _record(kind)[name]["first_week"]
    raise LookupError(f"{name} is not in the parts catalogue")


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
