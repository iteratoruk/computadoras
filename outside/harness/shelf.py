"""The shelf's fetch. Outside the seal.

It brings each scan of the record from where it was read and checks it against
its hash. It names itself honestly in every request, under one name. A host's
refusal is told as a refusal and written into the record of refusals. The
request is not sent again, under this name or another: this tool has one name.
"""
import datetime
import hashlib
import os
import subprocess
from dataclasses import dataclass, field

NAME = "library-fetch/1 (automated; curl)"
REFUSALS = (401, 403, 429, 451)
THE_HEAD = ("# Requests the shelf's fetch was refused\n\n"
            "Outside the seal. `outside/library/fetch` writes a line here when a host answers no to it. "
            "A request refused under an honest name is not sent again under another.\n\n"
            "| Day | Answer | Name given | Asked for |\n|---|---|---|---|\n")


@dataclass
class Told:
    on_the_shelf: list = field(default_factory=list)
    refused: list = field(default_factory=list)
    wrong: list = field(default_factory=list)


def fetch(books, scans, refusals):
    """Fetch what is not on the shelf, once each, and check every scan against the record."""
    told = Told()
    for book in books:
        kept = os.path.join(scans, book["file"])
        if not os.path.exists(kept):
            asked = subprocess.run(
                ["curl", "--silent", "--show-error", "--location", "--fail", "--user-agent", NAME,
                 "--output", kept, "--write-out", "%{http_code}", book["url"]],
                check=False, capture_output=True, text=True)
            answer = int(asked.stdout.strip() or 0) if asked.stdout.strip().isdigit() else 0
            if answer in REFUSALS:
                told.refused.append((book["url"], answer, NAME))
                _write_down(refusals, book["url"], answer)
                continue
        if not os.path.exists(kept):
            told.wrong.append(f"not fetched: {book['file']}")
            continue
        with open(kept, "rb") as scan:
            found = hashlib.sha256(scan.read()).hexdigest()
        if found != book["sha256"]:
            told.wrong.append(f"{book['file']} is {found}, the record says {book['sha256']}")
            continue
        told.on_the_shelf.append(book["file"])
    return told


def _write_down(refusals, url, answer):
    new = not os.path.exists(refusals)
    with open(refusals, "a", encoding="utf-8") as record:
        if new:
            record.write(THE_HEAD)
        record.write(f"| {datetime.date.today().isoformat()} | {answer} | `{NAME}` | {url} |\n")
