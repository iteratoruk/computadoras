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
import tempfile
import unittest

from harness.node import Stopped
from harness.seat import NotThePageSheSaw, Sitting
from support.roomcode import BIT, proms, space_for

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


if __name__ == "__main__":
    unittest.main()
