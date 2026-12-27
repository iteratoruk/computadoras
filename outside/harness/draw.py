"""How a campaign draw is made. Outside the seal.

No draw is made on the room's own number. The room commits and pushes a
request. In a second commit it lists the request in the log, under "Requests
waiting for a number", and pushes that: this records that Christopher has been
asked. Christopher gives a number. A number is refused unless a pushed commit
later than the request's own records the asking. A roll of a die is

    1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides)

where commit is the commit that last changed the request, number is
Christopher's, and die is the die's name. A die rolled once for each of
several things is named "die: thing".

Christopher's number is six throws of a die, in order, written as six
figures from 1 to 6.

A request is known by its file. It is drawn once, and the log is what
remembers. It may be withdrawn before its number is given, by a commit that
removes the file and says why. A withdrawn request is never drawn.
"""
import hashlib
import os
import re
import subprocess
import tomllib

HOW = '1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die\'s sides)'
WAITING = "## Requests waiting for a number"


class Refused(Exception):
    """The draw was not made."""


def roll(commit, number, die, sides):
    """The side that comes up, from 1 to sides."""
    digest = hashlib.sha256(f"{commit}:{number}:{die}".encode("utf-8")).hexdigest()
    return 1 + int(digest, 16) % sides


def _git(repo, *words):
    return subprocess.run(["git", *words], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


def _commit_of(request, repo):
    commit = _git(repo, "log", "-1", "--format=%H", "--", request)
    if not commit:
        raise Refused(f"{request} is not committed")
    if not os.path.exists(os.path.join(repo, request)):
        raise Refused(f"{request} has been withdrawn")
    if _git(repo, "status", "--porcelain", "--", request):
        raise Refused(f"{request} has changed since its commit")
    _git(repo, "fetch", "--quiet", "origin")
    if not _git(repo, "branch", "--remotes", "--contains", commit):
        raise Refused(f"{request} is committed but not pushed")
    return commit


def _waits(request, at, repo, log):
    """Whether the log, as one commit has it, lists the request as waiting for a number."""
    try:
        paper = _git(repo, "show", f"{at}:{log}")
    except subprocess.CalledProcessError:
        return False
    waiting = re.search(rf"^{re.escape(WAITING)}$(.*?)(?=^## |\Z)", paper, re.MULTILINE | re.DOTALL)
    return bool(waiting) and any(row.startswith(f"| `{request}` |") for row in waiting[1].splitlines())


def _asking_of(request, commit, repo, log):
    """The first pushed commit later than the request's own that lists it in the log as waiting, and whose parents do not.

    A row that a commit only inherits is no asking: it may have been written with the request, or before the request was changed.
    """
    def asks(at):
        parents = _git(repo, "rev-list", "--parents", "-1", at).split()[1:]
        return _waits(request, at, repo, log) and not any(_waits(request, parent, repo, log) for parent in parents)

    def first(tip):
        later = _git(repo, "rev-list", "--reverse", "--topo-order", "--ancestry-path", tip, f"^{commit}").split()
        return next((at for at in later if asks(at)), None)

    asking = first("--remotes=origin")
    if asking:
        return asking
    if first("HEAD"):
        raise Refused(f"the asking for {request} is committed but not pushed")
    raise Refused(f"{request} is pushed, but no later commit records that Christopher was asked for a number")


def _face(die, rolled):
    return next(face for face, sides in die["faces"].items() if rolled in sides)


def _check(die):
    for side in range(1, die["sides"] + 1):
        if sum(side in sides for sides in die["faces"].values()) != 1:
            raise Refused(f"side {side} of {die['name']} does not map to one face")


def draw(request, number, repo=".", log="outside/draws.md"):
    """Make the draw a pushed request asks for, write it to the log, and return (die, rolled, face) for each roll."""
    number = re.sub(r"[\s,]", "", str(number))
    if not re.fullmatch(r"[1-6]{6}", number):
        raise Refused("the number must be six throws of a die, in order")
    request = os.path.relpath(os.path.join(repo, request), repo).replace(os.sep, "/")
    log_path = os.path.join(repo, log)
    with open(log_path, encoding="utf-8") as paper:
        if f"- Request: `{request}`" in paper.read():
            raise Refused(f"{request} has already been drawn")
    commit = _commit_of(request, repo)
    asking = _asking_of(request, commit, repo, log)
    with open(os.path.join(repo, request), "rb") as paper:
        asked = tomllib.load(paper)
    for die in asked["die"]:
        _check(die)

    came_up, faces, lines = {}, [], []
    for die in asked["die"]:
        hangs_on = die.get("only_if")
        if hangs_on and came_up.get(hangs_on["die"]) != hangs_on["face"]:
            lines.append(f"- {die['name']}: not rolled. It is rolled only if {hangs_on['die']} is {hangs_on['face']}.")
            continue
        for name in [f"{die['name']}: {thing}" for thing in die["each"]] if "each" in die else [die["name"]]:
            rolled = roll(commit, number, name, die["sides"])
            came_up[name] = _face(die, rolled)
            faces.append((name, rolled, came_up[name]))
            lines.append(f"- {name}: {rolled} of {die['sides']}, {came_up[name]}")

    with open(log_path, "a", encoding="utf-8") as paper:
        paper.write("\n".join([
            "", f"### {asked['draw']}", "",
            f"- Request: `{request}`",
            f"- Commit of the request: `{commit}`",
            f"- Commit that recorded the asking: `{asking}`",
            f"- Christopher's number: {number}",
            f"- A roll is {HOW}.",
            *lines, "",
        ]))
    return faces
