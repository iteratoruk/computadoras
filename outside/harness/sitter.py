"""The sitter of rule 10, started the room's way A, and her context read back. Outside the seal.

The Agent tool copies the coordinator's last messages into every agent it
starts, so it cannot start a sitter who has the card and her keyboard and
nothing else. Way A is a separate headless session in an empty folder, given
no settings of the user's or the project's and no tool but her keyboard.

The room does not take that on trust. Every request the session sends goes
through outside/harness/wire.py, which writes its body down whole. given()
lists everything in those bodies that is not her own turn or the machine's
answer to her keys.
"""
import json

# Words that would show that something of the project had reached her. The brief is not searched for them.
OF_THE_PROJECT = (
    "FOUNDING", "CLAUDE.md", "computadoras", "Peter", "Hillier", "Flores", "listing", "cifra", "PROM", "4004", "emulat",
    "harness", "outside/", "inside/", "ledger", "spike", "Armando", "ruling", "the room", "MAME",
)


def message(brief, papers):
    """The one message of a sitter who is given papers and no keyboard: the brief, then each paper whole under its name."""
    return brief + "".join(f"\n\n===== {name} =====\n{text}" for name, text in papers)


def requests(wire):
    """The bodies of the requests for the model's answer, in order, from what wire.py wrote."""
    with open(wire, "rb") as written:
        lines = written.read().split(b"\n")
    bodies = []
    for head, body in zip(lines[0::2], lines[1::2]):
        if b"/v1/messages" in head and b"count_tokens" not in head and body[:1] == b"{":
            bodies.append(json.loads(body))
    return bodies


def _texts(content):
    if isinstance(content, str):
        return [content]
    return [block.get("text", json.dumps(block)) for block in content if block.get("type") != "tool_result"]


def given(bodies):
    """Everything she was given, as (where, text), each thing once: system text, tools, and every message not hers.

    Her own turns are left out, and so is what the machine answered to her keys. Anything else is in.
    """
    seen, listed = set(), []

    def note(where, text):
        if (where, text) not in seen:
            seen.add((where, text))
            listed.append((where, text))

    for body in bodies:
        system = body.get("system") or []
        for block in [{"text": system}] if isinstance(system, str) else system:
            note("system", block.get("text", json.dumps(block)))
        for tool in body.get("tools") or []:
            note(f"tool {tool['name']}", tool.get("description", ""))
        for number, message in enumerate(body.get("messages") or [], 1):
            if message["role"] == "assistant":
                continue
            for text in _texts(message["content"]):
                note(f"message {number}, {message['role']}", text)
    return listed


def of_the_project(listed, brief):
    """Each (where, word) at which a word of the project stands in what she was given, the brief apart."""
    return [
        (where, word) for where, text in listed if text.strip() != brief.strip()
        for word in OF_THE_PROJECT if word.lower() in text.lower()
    ]


def report(said):
    """Her report and, if there is none, why: from the lines the session wrote, one event a line.

    A session's last word is its report only if the session ended well. One that was cut off, by the
    account's limit or anything else, also ends with a last word, and that word is the notice and not hers.
    """
    last = None
    for line in said:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            last = event
    if last is None:
        return "", "the session ended with no last word"
    word = (last.get("result") or "").strip()
    if last.get("is_error"):
        named = [str(last[key]) for key in ("terminal_reason", "api_error") if last.get(key)]
        return "", f"the session was cut off ({', '.join(named) or 'an error'}): {word}"
    if not word:
        return "", "the session's last word was empty"
    return word, ""
