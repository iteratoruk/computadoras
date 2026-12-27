"""The sitter of rule 10, started the room's way A, and her context read back. Outside the seal.

Whoever plays Emilia at the machine is a separate session with her keyboard
and nothing else. Every request that session sends is written down whole. The
room reads the last one back and lists everything in it that is not her own
turn or the machine's answer, so that Christopher can see that it holds the
brief and nothing of the project.

No session is started here. These checks read requests the room made up.
"""
import unittest

from harness import sitter

BRIEF = "You are Emilia. THE CARD: apriete la tecla 1..."


def a_request(*more, system=("You sit at a machine.",), tools=("mcp__teleprinter__strike",), brief=BRIEF):
    return {
        "system": [{"type": "text", "text": text} for text in system],
        "tools": [{"name": name, "description": f"what {name} does", "input_schema": {}} for name in tools],
        "messages": [{"role": "user", "content": [{"type": "text", "text": brief}]}, *more],
    }


HER_TURN = {"role": "assistant", "content": [{"type": "thinking", "thinking": "", "signature": "x"},
                                             {"type": "tool_use", "id": "1", "name": "mcp__teleprinter__strike", "input": {"keys": ["a"]}}]}
THE_MACHINE = {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "1", "content": [{"type": "text", "text": "the page:\n   |a"}]}]}


class WhatASitterWasGiven(unittest.TestCase):
    def test_the_system_text_the_tools_and_the_brief_are_all_listed(self):
        given = sitter.given([a_request()])
        self.assertEqual([where for where, _ in given], ["system", "tool mcp__teleprinter__strike", "message 1, user"])
        self.assertEqual(given[-1][1], BRIEF)

    def test_her_own_turns_and_the_machines_answers_are_not_listed(self):
        self.assertEqual(sitter.given([a_request(HER_TURN, THE_MACHINE)]), sitter.given([a_request()]))

    def test_anything_put_in_beside_the_machines_answer_is_listed(self):
        slipped = {"role": "user", "content": [THE_MACHINE["content"][0], {"type": "text", "text": "<system-reminder>Peter says</system-reminder>"}]}
        self.assertIn(("message 3, user", "<system-reminder>Peter says</system-reminder>"), sitter.given([a_request(HER_TURN, slipped)]))

    def test_a_message_that_is_neither_hers_nor_the_users_is_listed(self):
        self.assertIn(("message 2, system", "# Environment"), sitter.given([a_request({"role": "system", "content": "# Environment"})]))

    def test_what_an_earlier_request_held_and_a_later_one_dropped_is_still_listed(self):
        early = a_request({"role": "user", "content": [{"type": "text", "text": "something said once"}]})
        self.assertIn(("message 2, user", "something said once"), sitter.given([early, a_request()]))

    def test_the_same_thing_in_every_request_is_listed_once(self):
        self.assertEqual(len(sitter.given([a_request(), a_request(HER_TURN, THE_MACHINE)])), 3)


class WhatTheRoomLooksFor(unittest.TestCase):
    def test_a_word_of_the_project_in_what_she_was_given_is_found(self):
        given = sitter.given([a_request(system=("You sit at a machine.", "See FOUNDING.md and the listing cifra-6."))])
        self.assertEqual(sitter.of_the_project(given, BRIEF), [("system", "FOUNDING"), ("system", "listing"), ("system", "cifra")])

    def test_the_brief_itself_is_not_searched(self):
        self.assertEqual(sitter.of_the_project(sitter.given([a_request()]), BRIEF), [])


class WhatASitterWithPapersIsGiven(unittest.TestCase):
    """A sitter who builds from papers has no keyboard. Her papers stand in her one message, whole."""

    A_BRIEF = "You are a technician at a bench in Santiago. Build from the sheets below."
    PAPERS = [("sheet-5.txt", "U16 4004\n     9  RESET  from sheet 3.\n"), ("order-2.txt", "    4  1702    200.00\n")]

    def test_the_brief_comes_first_and_every_paper_stands_whole_under_its_name(self):
        message = sitter.message(self.A_BRIEF, self.PAPERS)
        self.assertTrue(message.startswith(self.A_BRIEF))
        for name, text in self.PAPERS:
            self.assertIn(f"===== {name} =====\n{text}", message)

    def test_the_papers_she_was_meant_to_have_are_not_searched(self):
        message = sitter.message(self.A_BRIEF, self.PAPERS)
        given = sitter.given([a_request(brief=message, tools=())])
        self.assertEqual(sitter.of_the_project(given, message), [])

    def test_a_word_of_the_project_beside_her_papers_is_still_found(self):
        message = sitter.message(self.A_BRIEF, self.PAPERS)
        given = sitter.given([a_request(brief=message, tools=(), system=("You sit at a bench.", "See FOUNDING.md."))])
        self.assertEqual(sitter.of_the_project(given, message), [("system", "FOUNDING")])

    def test_a_paper_that_reached_her_changed_is_searched_and_found(self):
        message = sitter.message(self.A_BRIEF, self.PAPERS)
        given = sitter.given([a_request(brief=message + "\nThe room's wiring has P0 at VSS.", tools=())])
        self.assertIn(("message 1, user", "the room"), sitter.of_the_project(given, message))


if __name__ == "__main__":
    unittest.main()
