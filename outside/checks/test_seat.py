"""Her seat: a sitting at the machine that lasts over many visits. Outside the seal.

Whoever sits is given her keyboard and her page and nothing else. The node is
switched on once. Each visit strikes more keys, and the room plays the whole
sitting again from switch-on to find what her page shows now. A key her case
locks will not go down, and the keys after it in that visit are not struck.

The program in the node here is the room's own: it answers each key with the
line held at space for five bits, which her printer reads as a t.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

from harness.node import Stopped
from harness.seat import NotThePageSheSaw, Sitting
from support.roomcode import BIT, proms, space_for

KEYBOARD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "keyboard")

ANSWER = (
    "        FIM P0,$00\n        SRC P0\n"
    "IDLE:   JCN TZ,IDLE\n" + "        JMS BIT\n" * 12 + space_for(5) + "        JMS BIT\n" * 3 + "        JUN IDLE\n" + BIT
)


class ASitting(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.sitting = Sitting(self.folder.name)
        self.sitting.seat(proms(ANSWER))

    def tearDown(self):
        self.folder.cleanup()

    def test_switching_on_shows_an_empty_page_and_the_lock(self):
        visit = self.sitting.switch_on()
        self.assertEqual(visit.told, ["switched on", "   nothing on the page", "   the figure keys are locked"])
        self.assertEqual(visit.page, [""])

    def test_a_visit_tells_only_its_own_keys_and_shows_the_whole_page(self):
        self.sitting.switch_on()
        self.sitting.strike(["a"])
        visit = Sitting(self.folder.name).strike(["b"])
        self.assertEqual(visit.told, ["she strikes b", "   |atbt"])
        self.assertEqual(visit.page, ["atbt"])

    def test_a_locked_key_will_not_go_down_and_the_keys_after_it_are_not_struck(self):
        self.sitting.switch_on()
        visit = self.sitting.strike(["a", "1", "b"])
        self.assertEqual(visit.told, ["she strikes a", "   |at"])
        self.assertEqual(visit.will_not_go_down, "1")
        self.assertEqual(self.sitting.strike(["b"]).page, ["atbt"])

    def test_switching_on_again_begins_a_new_page(self):
        self.sitting.switch_on()
        self.sitting.strike(["a"])
        self.sitting.switch_on()
        self.assertEqual(self.sitting.strike(["b"]).page, ["bt"])

    def test_it_counts_her_keys_and_the_seconds_on_the_line(self):
        self.sitting.switch_on()
        self.sitting.strike(["a"])
        visit = self.sitting.strike(["b"])
        self.assertEqual((visit.keys_struck, visit.characters_printed), (2, 4))

    def test_a_page_that_comes_out_otherwise_when_played_again_is_not_shown(self):
        self.sitting.switch_on()
        self.sitting.strike(["a"])
        kept = os.path.join(self.folder.name, "keys.json")
        with open(kept, encoding="utf-8") as paper:
            sitting = json.load(paper)
        sitting["printed"][1] = [0x19, 0x19]
        with open(kept, "w", encoding="utf-8") as paper:
            json.dump(sitting, paper)
        with self.assertRaises(NotThePageSheSaw):
            self.sitting.strike(["b"])

    def test_a_sitting_longer_than_the_room_allows_stops_and_says_so(self):
        short = Sitting(self.folder.name, line_seconds=30)
        short.switch_on()
        with self.assertRaises(Stopped):
            short.strike(["a", "b", "a", "b", "a", "b", "a", "b"])

    def test_a_sitting_is_charged_by_its_turns_its_keys_and_its_printing(self):
        # Christopher's rate: a quarter of an hour to seat, half a minute a turn, a second a key,
        # and the printing at the machine's speed, rounded up to the quarter.
        self.sitting.switch_on()
        self.sitting.strike(["a"])
        visit = self.sitting.strike(["b"])
        self.assertEqual(visit.turns, 2)
        # 900 + 2 * 30 + 2 * 1 + 4 * 0.15 seconds is 16 minutes and a little: two quarters.
        self.assertEqual(visit.quarters_charged, 2)

    def test_looking_at_the_page_is_not_a_turn(self):
        self.sitting.switch_on()
        self.sitting.strike(["a"])
        self.assertEqual(self.sitting.strike([]).turns, 1)

    def test_she_cannot_move_the_hand_switch_from_her_seat(self):
        self.sitting.switch_on()
        with self.assertRaises(LookupError):
            self.sitting.strike(["<S2 to the line>"])

    def test_she_cannot_reach_the_wall_from_her_seat(self):
        self.sitting.switch_on()
        with self.assertRaises(LookupError):
            self.sitting.strike(["<mains off at the wall>"])


class HerKeyboardAsTheOnlyThingASitterHas(unittest.TestCase):
    """The sitter of rule 10 is a session that has three tools and no other: strike, page and off_and_on.

    They are her seat, wrapped. The wrapper speaks the model context protocol on its standard input and output.
    """

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        Sitting(self.folder.name).seat(proms(ANSWER))
        Sitting(self.folder.name).switch_on()
        self.wrapper = subprocess.Popen(
            [sys.executable, KEYBOARD], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
            env={**os.environ, "SEAT": self.folder.name},
        )

    def tearDown(self):
        self.wrapper.stdin.close()
        self.wrapper.wait(timeout=10)
        self.wrapper.stdout.close()
        self.folder.cleanup()

    def ask(self, method, **params):
        self.wrapper.stdin.write(json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}) + "\n")
        self.wrapper.stdin.flush()
        return json.loads(self.wrapper.stdout.readline())["result"]

    def test_it_offers_three_tools_and_no_other(self):
        self.ask("initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={"name": "check", "version": "0"})
        self.assertEqual([tool["name"] for tool in self.ask("tools/list")["tools"]], ["strike", "page", "off_and_on"])

    def test_what_it_tells_a_sitter_names_nothing_but_her_machine(self):
        told = json.dumps(self.ask("initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={}))
        told += json.dumps(self.ask("tools/list"))
        for word in ("outside", "computadoras", "Peter", "emulat", "harness", "PROM", "node", "room", "/home"):
            self.assertNotIn(word.lower(), told.lower())

    def test_striking_keys_shows_what_her_seat_shows(self):
        shown = self.ask("tools/call", name="strike", arguments={"keys": ["a"]})
        self.assertEqual(shown["content"][0]["text"].splitlines(), ["she strikes a", "   |at", "the page:", "   |at"])

    def test_a_key_her_keyboard_does_not_have_is_said_and_nothing_is_struck(self):
        shown = self.ask("tools/call", name="strike", arguments={"keys": ["<S2 to the line>"]})
        self.assertIn("Nothing was struck", shown["content"][0]["text"])
        self.assertEqual(self.ask("tools/call", name="page", arguments={})["content"][0]["text"].splitlines(), ["the page:", "   |"])

    def test_off_and_on_gives_a_clean_page(self):
        self.ask("tools/call", name="strike", arguments={"keys": ["a"]})
        shown = self.ask("tools/call", name="off_and_on", arguments={})
        self.assertEqual(shown["content"][0]["text"].splitlines()[-2:], ["the page:", "   |"])


if __name__ == "__main__":
    unittest.main()
