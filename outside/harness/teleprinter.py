"""Her machine as she meets it: the page it prints and the keys it lets her strike. Outside the seal.

The code is International Telegraph Alphabet No. 2, bit 1 lowest. The keyboard
is the narrow one of figure 7 in the 1964 description of the Siemens T100: a
row of figure keys of its own, + on the Z key and ? on the B key, small
letters, and a lock on the keys the case in force cannot print.

The record of figures holds only what the room has read or the alphabet fixes.
A figure with no type in the record is shown as unknown, not guessed.
"""

LETTER_SHIFT, FIGURE_SHIFT, CARRIAGE_RETURN, LINE_FEED, SPACE = 0x1F, 0x1B, 0x08, 0x02, 0x04

_LETTERS = {
    0x03: "a", 0x19: "b", 0x0E: "c", 0x09: "d", 0x01: "e", 0x0D: "f", 0x1A: "g", 0x14: "h", 0x06: "i",
    0x0B: "j", 0x0F: "k", 0x12: "l", 0x1C: "m", 0x0C: "n", 0x18: "o", 0x16: "p", 0x17: "q", 0x0A: "r",
    0x05: "s", 0x10: "t", 0x07: "u", 0x1E: "v", 0x13: "w", 0x1D: "x", 0x15: "y", 0x11: "z",
}
_FIGURES = {
    0x17: "1", 0x13: "2", 0x01: "3", 0x0A: "4", 0x10: "5", 0x15: "6", 0x07: "7", 0x06: "8", 0x18: "9",
    0x16: "0", 0x11: "+", 0x19: "?",
}
_NAMED_KEYS = {"<1...>": FIGURE_SHIFT, "<A...>": LETTER_SHIFT, "<cr>": CARRIAGE_RETURN, "<lf>": LINE_FEED, " ": SPACE}
# Keys that carry a letter and nothing else. They share their characters with the figure row.
_LETTER_ONLY = "qwertyuiop"
_BLOT = "#"


class Locked(Exception):
    """She struck a key that the case her machine is in holds down."""


def case_after(character, case):
    """The case her printer is in once it has taken this character."""
    return {LETTER_SHIFT: "letters", FIGURE_SHIFT: "figures"}.get(character, case)


def page(printed, case="letters"):
    """The lines her page shows after these characters, top line first."""
    lines, column = [[]], 0
    for character in printed:
        case = case_after(character, case)
        if character in (LETTER_SHIFT, FIGURE_SHIFT, 0x00):
            continue
        if character == CARRIAGE_RETURN:
            column = 0
        elif character == LINE_FEED:
            lines.append([])
        else:
            line = lines[-1]
            line.extend(" " * (column + 1 - len(line)))
            struck = " " if character == SPACE else _type(character, case)
            line[column] = struck if line[column] == " " else _BLOT
            column += 1
    return ["".join(line) for line in lines]


def _type(character, case):
    if case == "letters":
        return _LETTERS[character]
    return _FIGURES.get(character, f"<figure of {_LETTERS[character]}>")


def key(name, case):
    """The character her keyboard sends when she strikes this key, with her machine in this case."""
    if name in _NAMED_KEYS:
        return _NAMED_KEYS[name]
    for character, top in _FIGURES.items():
        if top == name:
            if name.isdigit() and case == "letters":
                raise Locked(f"the key {name} is locked in letters")
            return character
    for character, top in _LETTERS.items():
        if top == name:
            if name in _LETTER_ONLY and case == "figures":
                raise Locked(f"the key {name} is locked in figures")
            return character
    raise LookupError(f"her keyboard has no key {name!r} in the room's record")
