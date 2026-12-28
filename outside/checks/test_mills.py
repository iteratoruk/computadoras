"""The mills that send by hand. Outside the seal.

Spike 6, the smallest synthetic economy: a hidden truth for each item each day, and mills that
shade a figure, forget one, send late or send nothing. What a mill sends is a record and not the
thing: it carries only what CORFO's paper would carry. What happened is kept apart, for a gate.

Every seed here is fixed so that a failure can be replayed.
"""
import re
import unittest
from datetime import date

from harness.mills import Economy, Habits, Mill, drawn

WHOLE = re.compile(r"^[0-7] \d{1,6}\+\?$")  # a turn whole in the pilot's form, as informe-2.lst has it
MONDAY = date(1972, 2, 7)
TUESDAY = date(1972, 2, 8)
SATURDAY = date(1972, 2, 12)
SUNDAY = date(1972, 2, 13)
LEVELS = {1: 20000, 2: 3000, 3: 900, 4: 40, 5: 600, 6: 9000}


def mill(**habits):
    return Mill(417, "a mill of the room's", LEVELS, Habits(**habits))


def one(**habits):
    return Economy("a fixed seed", [mill(**habits)], first=MONDAY)


class TheTruth(unittest.TestCase):
    def test_the_same_seed_gives_the_same_truth_and_the_same_paper(self):
        first, second = one(slips=0.5, forgets=0.5), one(slips=0.5, forgets=0.5)
        self.assertEqual(first.truth(417, MONDAY), second.truth(417, MONDAY))
        self.assertEqual(first.sendings(MONDAY), second.sendings(MONDAY))

    def test_another_seed_gives_another_truth(self):
        other = Economy("another seed", [mill()], first=MONDAY)
        self.assertNotEqual(one().truth(417, MONDAY), other.truth(417, MONDAY))

    def test_a_working_day_has_six_items_and_each_fits_six_figures(self):
        truth = one().truth(417, MONDAY)
        self.assertEqual(sorted(truth), [1, 2, 3, 4, 5, 6])
        self.assertTrue(all(0 <= figure <= 999999 for figure in truth.values()))

    def test_a_mill_has_no_truth_on_a_sunday(self):
        self.assertIsNone(one().truth(417, SUNDAY))

    def test_what_a_mill_does_to_its_paper_does_not_move_the_truth(self):
        self.assertEqual(one().truth(417, MONDAY), one(shades=0.1, forgets=1.0, slips=1.0).truth(417, MONDAY))


class AnHonestMill(unittest.TestCase):
    def test_it_sends_the_day_itself_with_the_plant_and_the_day_first(self):
        (sending,) = one().sendings(MONDAY)
        self.assertEqual((sending.mill, sending.about, sending.sent), (417, MONDAY, MONDAY))
        self.assertEqual(sending.lines[0], "0 41707+?")

    def test_every_line_is_whole_in_the_pilots_form_and_carries_the_true_figure(self):
        economy = one()
        (sending,) = economy.sendings(MONDAY)
        truth = economy.truth(417, MONDAY)
        self.assertTrue(all(WHOLE.match(line) for line in sending.lines))
        self.assertEqual(sending.lines[1:], [f"{item} {truth[item]}+?" for item in range(1, 7)])

    def test_nothing_taken_in_is_sent_as_a_nought_and_not_left_out(self):
        economy = one()
        day = next(d for d in (date(1972, 2, n) for n in range(7, 13)) if economy.truth(417, d)[3] == 0)
        (sending,) = economy.sendings(day)
        self.assertIn("3 0+?", sending.lines)

    def test_it_sends_nothing_on_a_sunday(self):
        self.assertEqual(one().sendings(SUNDAY), [])


class WhatAMillDoes(unittest.TestCase):
    def test_a_mill_that_shades_sends_more_cloth_than_it_made_and_nothing_else_changed(self):
        economy = one(shades=0.08)
        (sending,) = economy.sendings(MONDAY)
        truth = economy.truth(417, MONDAY)
        self.assertEqual(sending.lines[1], f"1 {round(truth[1] * 1.08)}+?")
        self.assertEqual(sending.lines[2:], [f"{item} {truth[item]}+?" for item in range(2, 7)])

    def test_a_mill_that_forgets_leaves_one_item_out(self):
        (sending,) = one(forgets=1.0).sendings(MONDAY)
        self.assertEqual(len(sending.lines), 6)
        self.assertEqual(sending.lines[0], "0 41707+?")

    def test_a_late_mill_sends_the_day_on_its_next_working_day_under_the_days_own_number(self):
        economy = one(late=1.0)
        self.assertEqual(economy.sendings(MONDAY), [])
        (sending,) = economy.sendings(TUESDAY)
        self.assertEqual((sending.about, sending.sent), (MONDAY, TUESDAY))
        self.assertEqual(sending.lines[0], "0 41707+?")

    def test_nothing_is_sent_about_a_day_before_the_sending_began(self):
        late = Economy("a fixed seed", [mill(late=1.0)], first=TUESDAY)
        self.assertEqual(late.sendings(TUESDAY), [])
        self.assertEqual(Economy("a fixed seed", [mill()], first=TUESDAY).sendings(MONDAY), [])

    def test_a_saturday_sent_late_comes_on_the_monday(self):
        (sending,) = one(late=1.0).sendings(date(1972, 2, 14))
        self.assertEqual(sending.about, SATURDAY)

    def test_a_mill_that_sends_nothing_sends_nothing_and_still_made_cloth(self):
        economy = one(nothing=1.0)
        self.assertEqual([economy.sendings(date(1972, 2, n)) for n in range(7, 15)], [[]] * 8)
        self.assertGreater(economy.truth(417, MONDAY)[1], 0)


class SlipsOfTheHand(unittest.TestCase):
    """No node stands between her and the line, so nothing refuses a slip. The clerk reads it."""

    def slipped(self, kind):
        for n in range(200):
            economy = Economy(f"seed {n}", [mill(slips=1.0)], first=MONDAY)
            (sending,) = economy.sendings(MONDAY)
            if any(kind in did for did in economy.account(417, MONDAY).did):
                return economy, sending
        self.fail(f"no seed in two hundred gave the slip: {kind}")

    def test_a_mill_that_slips_spoils_one_line_and_the_account_says_which(self):
        economy = one(slips=1.0)
        (sending,) = economy.sendings(MONDAY)
        (did,) = economy.account(417, MONDAY).did
        self.assertTrue(did.startswith("slip: "))

    def test_figures_struck_in_letters_print_as_the_letters_on_the_same_keys(self):
        _, sending = self.slipped("in letters")
        spoiled = [line for line in sending.lines if not WHOLE.match(line)]
        self.assertEqual(len(spoiled), 1)
        self.assertRegex(spoiled[0], r"^[qwertyuiop] [qwertyuiop]{1,6}zb$")

    def test_the_space_left_out(self):
        _, sending = self.slipped("no space")
        self.assertEqual(len([line for line in sending.lines if re.match(r"^\d{2,7}\+\?$", line)]), 1)

    def test_the_end_of_the_turn_left_off(self):
        _, sending = self.slipped("no end")
        self.assertEqual(len([line for line in sending.lines if re.match(r"^[0-7] \d{1,6}$", line)]), 1)

    def test_an_item_sent_twice_and_the_second_is_the_true_one(self):
        economy, sending = self.slipped("twice")
        truth = economy.truth(417, MONDAY)
        self.assertEqual(len(sending.lines), 8)
        self.assertTrue(all(WHOLE.match(line) for line in sending.lines))
        items = [int(line[0]) for line in sending.lines]
        twice = next(item for item in items if items.count(item) == 2)
        first, second = [line for line in sending.lines if line.startswith(f"{twice} ")]
        self.assertNotEqual(first, second)
        self.assertEqual(second, f"{twice} {truth[twice]}+?")


class TheRecordAndTheThing(unittest.TestCase):
    def test_a_sending_carries_nothing_but_what_the_paper_carries(self):
        (sending,) = one(shades=0.08, slips=1.0).sendings(MONDAY)
        self.assertEqual(sorted(vars(sending)), ["about", "lines", "mill", "sent"])

    def test_the_account_holds_the_truth_and_what_the_mill_did(self):
        economy = one(shades=0.08, forgets=1.0)
        account = economy.account(417, MONDAY)
        self.assertEqual(account.truth, economy.truth(417, MONDAY))
        self.assertIn("shaded item 1", account.did)
        self.assertTrue(any(did.startswith("forgot item ") for did in account.did))

    def test_the_account_of_a_day_with_no_paper_says_why(self):
        self.assertEqual(one(nothing=1.0).account(417, MONDAY).did, ("sent nothing",))
        self.assertEqual(one(late=1.0).account(417, MONDAY).did, ("sent late",))


class MillsDrawnFromTheSeed(unittest.TestCase):
    """Nobody chooses which mill shades. A mill's levels and habits come from the seed."""

    NAMES = [(101, "first"), (102, "second"), (103, "third"), (104, "fourth")]

    def test_the_same_seed_draws_the_same_mills(self):
        self.assertEqual(drawn("a fixed seed", self.NAMES), drawn("a fixed seed", self.NAMES))

    def test_another_seed_draws_other_habits(self):
        self.assertNotEqual(drawn("a fixed seed", self.NAMES), drawn("another seed", self.NAMES))

    def test_every_habit_is_a_chance_and_no_mill_is_silent_for_good(self):
        for seed in range(50):
            for one_mill in drawn(f"seed {seed}", self.NAMES):
                habits = one_mill.habits
                self.assertTrue(0 <= habits.shades <= 0.15)
                for chance in (habits.forgets, habits.late, habits.nothing, habits.slips):
                    self.assertTrue(0 <= chance <= 0.5)
                self.assertTrue(all(1 <= level <= 999999 for level in one_mill.levels.values()))


class TheCommand(unittest.TestCase):
    """outside/mills <the seed> <a day> shows CORFO's paper. Only --account shows what is behind it."""

    def run_it(self, *words):
        import os
        import subprocess
        command = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mills")
        return subprocess.run([command, *words], capture_output=True, text=True)

    def test_a_day_prints_each_mills_lines_under_its_name_and_no_word_of_what_is_behind_them(self):
        told = self.run_it("a fixed seed", "1972-02-08")
        self.assertEqual(told.returncode, 0, told.stderr)
        self.assertRegex(told.stdout, r"(?m)^   \|0 \d{5}\+\?$")
        for word in ("truth", "shaded", "forgot", "slip", "late", "nothing", "habits"):
            self.assertNotIn(word, told.stdout)

    def test_the_same_seed_and_day_print_the_same_paper(self):
        self.assertEqual(self.run_it("a fixed seed", "1972-02-08").stdout, self.run_it("a fixed seed", "1972-02-08").stdout)

    def test_a_day_before_the_seventh_of_february_is_refused(self):
        told = self.run_it("a fixed seed", "1972-02-05")
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("7 February 1972", told.stderr)

    def test_the_account_is_asked_for_by_name_and_says_it_is_for_a_gate(self):
        told = self.run_it("--account", "a fixed seed", "1972-02-08")
        self.assertEqual(told.returncode, 0, told.stderr)
        self.assertIn("for a gate", told.stdout)
        self.assertIn("truth", told.stdout)


if __name__ == "__main__":
    unittest.main()
