"""How a campaign draw is made. Outside the seal.

No draw is made on the room's own number. The room commits and pushes a
request. Christopher gives a number. A roll of a die is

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
            f"- Christopher's number: {number}",
            f"- A roll is {HOW}.",
            *lines, "",
        ]))
    return faces
