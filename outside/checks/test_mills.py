"""The mills that send by hand. Outside the seal.

Spike 6: a hidden truth for each item each day, with stock carried and a recipe between fibre, yarn
and cloth, and mills that shade a figure, forget one, send late or send nothing. What a mill sends
is a record and not the thing: it carries only what CORFO's paper would carry. Christopher holds
the seed. The room sees a day's paper when the day comes, and the score at a gate, by cause and
never by mill.

Every seed here is the checks' own, fixed so that a failure can be replayed.
"""
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from datetime import date, timedelta

from harness import mills
from harness.mills import Economy, Habits, Mill, drawn

WHOLE = re.compile(r"^[0-9] \d{1,6}\+\?$")  # a turn whole in the pilot's form, with nine items
MONDAY = date(1972, 2, 7)
TUESDAY = date(1972, 2, 8)
SATURDAY = date(1972, 2, 12)
SUNDAY = date(1972, 2, 13)
NEXT_MONDAY = date(1972, 2, 14)
DAYS = [MONDAY + timedelta(days=n) for n in range(28) if (MONDAY + timedelta(days=n)).weekday() != 6]
OUTSIDE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = [(101, "first"), (102, "second"), (103, "third"), (104, "fourth")]


def mill(**habits):
    return Mill(417, "a mill of the room's", capacity=20000, yarn_per_metre=0.2, fibre_per_kilo=1.1,
                fuel_per_metre=0.03, power_per_metre=0.5, habits=Habits(**habits))


def one(**habits):
    return Economy("a fixed seed", [mill(**habits)], first=MONDAY)


class TheTruth(unittest.TestCase):
    def test_the_same_seed_gives_the_same_truth_and_the_same_paper(self):
        first, second = one(slips=0.5, forgets=0.5), one(slips=0.5, forgets=0.5)
        self.assertEqual(first.truth(417, TUESDAY), second.truth(417, TUESDAY))
        self.assertEqual(first.sendings(TUESDAY), second.sendings(TUESDAY))

    def test_another_seed_gives_another_truth(self):
        other = Economy("another seed", [mill()], first=MONDAY)
        self.assertNotEqual(one().truth(417, MONDAY), other.truth(417, MONDAY))

    def test_a_working_day_has_nine_items_and_each_fits_six_figures(self):
        truth = one().truth(417, MONDAY)
        self.assertEqual(sorted(truth), [1, 2, 3, 4, 5, 6, 7, 8, 9])
        self.assertTrue(all(0 <= figure <= 999999 for figure in truth.values()))

    def test_a_mill_has_no_truth_on_a_sunday(self):
        self.assertIsNone(one().truth(417, SUNDAY))

    def test_what_a_mill_does_to_its_paper_does_not_move_the_truth(self):
        self.assertEqual(one().truth(417, SATURDAY), one(shades=0.1, forgets=1.0, slips=1.0).truth(417, SATURDAY))


class StockAndTheRecipe(unittest.TestCase):
    """Built to the exam of March 1973: a true capacity, two true norms, and stock carried from day to day."""

    def setUp(self):
        self.economy = one()
        self.days = [self.economy.truth(417, day) for day in DAYS]

    def test_no_day_makes_more_cloth_than_the_mill_can(self):
        self.assertTrue(all(day[1] <= 20000 for day in self.days))

    def test_fibre_in_stock_is_yesterdays_and_what_came_less_what_the_yarn_took(self):
        for yesterday, today in zip(self.days, self.days[1:]):
            self.assertEqual(today[7], yesterday[7] + today[3] - round(today[2] * 1.1))

    def test_fuel_in_stock_never_falls_by_more_than_was_burned(self):
        for yesterday, today in zip(self.days, self.days[1:]):
            self.assertGreaterEqual(today[8], yesterday[8] - today[5])

    def test_fuel_burned_follows_the_cloth(self):
        self.assertTrue(all(day[5] == round(day[1] * 0.03) for day in self.days))

    def test_no_more_cloth_is_sent_out_than_was_made_and_not_yet_sent(self):
        made = sent = 0
        for day in self.days:
            made += day[1]
            sent += day[9]
            self.assertLessEqual(sent, made)

    def test_a_mill_with_no_fibre_spins_no_yarn(self):
        starved = Economy("a fixed seed", [mill()], first=MONDAY, lorries=0.0)
        last = [starved.truth(417, day) for day in DAYS][-1]
        self.assertEqual((last[1], last[2]), (0, 0))
        self.assertLess(last[7], 2)  # less than one kilogram of yarn would take

    def test_stocks_are_never_less_than_nothing(self):
        self.assertTrue(all(day[7] >= 0 and day[8] >= 0 for day in self.days))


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
        self.assertEqual(sending.lines[1:], [f"{item} {truth[item]}+?" for item in range(1, 10)])

    def test_nothing_taken_in_is_sent_as_a_nought_and_not_left_out(self):
        economy = one()
        day = next(d for d in DAYS if economy.truth(417, d)[3] == 0)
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
        self.assertEqual(sending.lines[2:], [f"{item} {truth[item]}+?" for item in range(2, 10)])

    def test_a_mill_that_forgets_leaves_one_item_out(self):
        (sending,) = one(forgets=1.0).sendings(MONDAY)
        self.assertEqual(len(sending.lines), 9)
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
        (sending,) = one(late=1.0).sendings(NEXT_MONDAY)
        self.assertEqual(sending.about, SATURDAY)

    def test_a_mill_that_sends_nothing_sends_nothing_and_still_made_cloth(self):
        economy = one(nothing=1.0)
        self.assertEqual([economy.sendings(day) for day in DAYS[:8]], [[]] * 8)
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
        (did,) = one(slips=1.0).account(417, MONDAY).did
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
        self.assertEqual(len([line for line in sending.lines if re.match(r"^[0-9] \d{1,6}$", line)]), 1)

    def test_an_item_sent_twice_and_the_second_is_the_true_one(self):
        economy, sending = self.slipped("twice")
        truth = economy.truth(417, MONDAY)
        self.assertEqual(len(sending.lines), 11)
        self.assertTrue(all(WHOLE.match(line) for line in sending.lines))
        items = [int(line[0]) for line in sending.lines]
        twice = next(item for item in items if items.count(item) == 2)
        first, second = [line for line in sending.lines if line.startswith(f"{twice} ")]
        self.assertNotEqual(first, second)
        self.assertEqual(second, f"{twice} {truth[twice]}+?")


class TheDayKeyedWrong(unittest.TestCase):
    """A worker may key the line of item 0 with the number of the working day before. Only from the next turn's paper."""

    NEXT_TURN = date(1972, 2, 21)

    def wrong(self):
        return Economy("a fixed seed", [mill(wrong_day=1.0)], first=MONDAY, wrong_day_from=TUESDAY)

    def test_the_line_of_0_carries_the_working_day_before_and_every_figure_is_the_days_own(self):
        economy = self.wrong()
        (sending,) = economy.sendings(TUESDAY)
        truth = economy.truth(417, TUESDAY)
        self.assertEqual(sending.lines[0], "0 41707+?")
        self.assertEqual(sending.lines[1:], [f"{item} {truth[item]}+?" for item in range(1, 10)])

    def test_a_monday_keyed_wrong_carries_the_saturday(self):
        (sending,) = self.wrong().sendings(NEXT_MONDAY)
        self.assertEqual(sending.lines[0], "0 41712+?")

    def test_the_account_says_so(self):
        self.assertIn("wrong day in item 0", self.wrong().account(417, TUESDAY).did)

    def test_before_the_day_it_begins_no_paper_is_touched(self):
        economy = self.wrong()
        (sending,) = economy.sendings(MONDAY)
        self.assertEqual(sending.lines[0], "0 41707+?")
        self.assertEqual(economy.account(417, MONDAY).did, ())

    def test_with_no_day_given_it_never_begins(self):
        economy = Economy("a fixed seed", [mill(wrong_day=1.0)], first=MONDAY)
        for day in DAYS[:12]:
            self.assertEqual(economy.sendings(day)[0].lines[0], f"0 417{day.day:02d}+?")

    def test_it_moves_no_figure_of_the_truth(self):
        self.assertEqual(self.wrong().truth(417, SATURDAY), one().truth(417, SATURDAY))

    def test_drawn_mills_have_it_as_a_small_chance(self):
        for drawn_mill in drawn("a fixed seed", NAMES):
            self.assertTrue(0 <= drawn_mill.habits.wrong_day <= 0.10)

    def test_it_begins_with_the_next_turn_by_the_record(self):
        with open(os.path.join(OUTSIDE, "economy", "mills.toml"), "rb") as paper:
            self.assertEqual(tomllib.load(paper)["wrong_day_from"], self.NEXT_TURN)

    def test_the_paper_of_7_to_19_february_stands_as_it_was_made(self):
        """The hash was taken from the command before the wrong day was written, with the checks' own seed.

        The command no longer writes that fortnight: its seed is lost and the record begins on 21 February. So the
        same paper is asked of the harness, with the record's four names and the fortnight's own first day.
        """
        folder = tempfile.mkdtemp()
        with open(os.path.join(OUTSIDE, "economy", "mills.toml"), "rb") as paper:
            names = [(told["number"], told["name"]) for told in tomllib.load(paper)["mill"]]
        mills.write_paper("a fixed seed", names, MONDAY, MONDAY, date(1972, 2, 19), folder,
                          wrong_day_from=self.NEXT_TURN, second_form_from=self.NEXT_TURN)
        whole = b""
        for name in sorted(os.listdir(folder)):
            with open(os.path.join(folder, name), "rb") as paper:
                whole += paper.read()
        self.assertEqual(len(os.listdir(folder)), 12)
        self.assertEqual(hashlib.sha256(whole).hexdigest(), "4331f39d3567e7f4da02efadb85cea430d8974ea61dc9eb3bb7c091d0147c380")


class TheSecondForm(unittest.TestCase):
    """From the next turn: item 6 is fibre used and not electricity, and a stock is sent only on a day it was counted."""

    NEXT_TURN = date(1972, 2, 21)

    def second(self, **habits):
        return Economy("a fixed seed", [mill(**habits)], first=MONDAY, second_form_from=TUESDAY)

    def test_item_6_is_the_fibre_the_yarn_took(self):
        truth = self.second().truth(417, TUESDAY)
        self.assertEqual(truth[6], round(truth[2] * 1.1))

    def test_before_the_day_item_6_is_electricity_still(self):
        self.assertEqual(self.second().truth(417, MONDAY), one().truth(417, MONDAY))

    def test_nothing_else_of_the_truth_moves(self):
        first, second = one().truth(417, SATURDAY), self.second().truth(417, SATURDAY)
        self.assertEqual({item: first[item] for item in first if item != 6}, {item: second[item] for item in second if item != 6})

    def test_the_sector_can_keep_the_fibres_sum_from_what_came_and_what_was_used(self):
        economy = self.second()
        for before, day in zip(DAYS[1:11], DAYS[2:12]):
            yesterday, today = economy.truth(417, before), economy.truth(417, day)
            self.assertEqual(today[7], yesterday[7] + today[3] - today[6])

    def test_a_mill_that_counts_only_on_saturdays_sends_no_stock_on_a_tuesday(self):
        (sending,) = self.second().sendings(TUESDAY)
        self.assertEqual([int(line[0]) for line in sending.lines], [0, 1, 2, 3, 4, 5, 6, 9])
        self.assertIn("store not counted", self.second().account(417, TUESDAY).did)

    def test_every_saturday_the_store_is_counted_and_sent(self):
        economy = self.second()
        for saturday in (SATURDAY, SATURDAY + timedelta(days=7)):
            (sending,) = economy.sendings(saturday)
            truth = economy.truth(417, saturday)
            self.assertIn(f"7 {truth[7]}+?", sending.lines)
            self.assertIn(f"8 {truth[8]}+?", sending.lines)
            self.assertEqual(economy.account(417, saturday).did, ())

    def test_a_mill_that_counts_every_day_sends_the_stock_every_day(self):
        (sending,) = self.second(counts=1.0).sendings(TUESDAY)
        self.assertEqual(len(sending.lines), 10)

    def test_before_the_day_the_stock_is_sent_every_day_as_it_was(self):
        (sending,) = self.second().sendings(MONDAY)
        self.assertEqual(len(sending.lines), 10)

    def test_with_no_day_given_the_first_form_stands(self):
        economy = one()
        for day in DAYS[:12]:
            self.assertEqual(len(economy.sendings(day)[0].lines), 10)

    def test_a_stock_not_counted_cannot_be_forgotten(self):
        economy = self.second(forgets=1.0)
        for day in DAYS[1:12]:
            (sending,) = economy.sendings(day)
            did = economy.account(417, day).did
            self.assertFalse(day.weekday() != 5 and ("forgot item 7" in did or "forgot item 8" in did))
            self.assertIn(len(sending.lines), (7, 8, 9))

    def test_drawn_mills_count_on_other_days_by_a_habit(self):
        for drawn_mill in drawn("a fixed seed", NAMES):
            self.assertTrue(0 <= drawn_mill.habits.counts <= 0.5)

    def test_it_begins_with_the_next_turn_by_the_record(self):
        with open(os.path.join(OUTSIDE, "economy", "mills.toml"), "rb") as paper:
            self.assertEqual(tomllib.load(paper)["second_form_from"], self.NEXT_TURN)

    def test_a_stock_that_was_not_due_is_not_counted_among_the_figures_owed(self):
        economy = Economy("a fixed seed", [Mill(n, name, 20000, 0.2, 1.1, 0.03, 0.5) for n, name in NAMES],
                          first=MONDAY, second_form_from=MONDAY)
        rows = []
        for number in economy.mills:
            for day in DAYS[:6]:
                truth = economy.truth(number, day)
                shown = [str(truth[item]) if item not in (7, 8) or day == SATURDAY else "=" for item in range(1, 10)]
                rows.append(f"{number} {day.day:02d} " + " ".join(shown))
        score = mills.score(economy, MONDAY, SATURDAY, "\n".join(rows) + "\n", down=[])
        self.assertEqual(score.figures, 4 * (6 * 7 + 2))
        self.assertEqual((score.came_true, score.came_true_and_right), (176, 176))
        self.assertEqual(score.never_sent + score.invented_by_the_sheet + score.lost_by_the_sheet, 0)

    def test_a_sum_the_office_keeps_where_no_count_was_due_is_not_an_invention(self):
        economy = Economy("a fixed seed", [mill()], first=MONDAY, second_form_from=MONDAY)
        truth = economy.truth(417, TUESDAY)
        row = f"417 08 " + " ".join(str(truth[item]) if item not in (7, 8) else "=12345" for item in range(1, 10)) + "\n"
        score = mills.score(economy, TUESDAY, TUESDAY, row, down=[])
        self.assertEqual((score.figures, score.came_true_and_right, score.invented_by_the_sheet), (7, 7, 0))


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
    """Nobody chooses which mill shades. A mill's size, its norms and its habits come from the seed."""

    def test_the_same_seed_draws_the_same_mills(self):
        self.assertEqual(drawn("a fixed seed", NAMES), drawn("a fixed seed", NAMES))

    def test_another_seed_draws_other_habits(self):
        self.assertNotEqual(drawn("a fixed seed", NAMES), drawn("another seed", NAMES))

    def test_every_habit_is_a_chance_and_no_mill_is_silent_for_good(self):
        for seed in range(50):
            for one_mill in drawn(f"seed {seed}", NAMES):
                habits = one_mill.habits
                self.assertTrue(0 <= habits.shades <= 0.15)
                for chance in (habits.forgets, habits.late, habits.nothing, habits.slips):
                    self.assertTrue(0 <= chance <= 0.5)

    def test_no_mill_is_larger_than_the_one_mill_whose_plan_was_printed(self):
        # Sumar's cotton plant, planned for 1973: 21,600,000 metres in the year, and a year is 305 working days.
        for seed in range(50):
            for one_mill in drawn(f"seed {seed}", NAMES):
                self.assertTrue(10000 <= one_mill.capacity <= 70800)


class ThePaperOnFile(unittest.TestCase):
    """Christopher runs it once a turn with his seed. Each day's paper goes to its own file, with nothing of the truth."""

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.written = mills.write_paper("a fixed seed", NAMES, MONDAY, MONDAY, NEXT_MONDAY, self.folder)

    def read(self, day):
        with open(os.path.join(self.folder, f"{day.isoformat()}.txt")) as paper:
            return paper.read()

    def test_each_working_day_has_its_own_file_and_a_sunday_has_none(self):
        self.assertEqual(sorted(os.listdir(self.folder)), [f"1972-02-{n:02d}.txt" for n in (7, 8, 9, 10, 11, 12, 14)])
        self.assertEqual(len(self.written), 7)

    def test_a_file_holds_each_mills_lines_under_its_name_and_no_word_of_what_is_behind_them(self):
        paper = self.read(TUESDAY)
        self.assertRegex(paper, r"(?m)^   \|0 \d{5}\+\?$")
        for number, name in NAMES:
            self.assertIn(f"{number} {name}", paper)
        for word in ("truth", "shaded", "forgot", "slip", "late", "nothing", "habits", "capacity", "a fixed seed"):
            self.assertNotIn(word, paper)

    def test_the_same_seed_writes_the_same_files(self):
        again = tempfile.mkdtemp()
        mills.write_paper("a fixed seed", NAMES, MONDAY, MONDAY, NEXT_MONDAY, again)
        with open(os.path.join(again, "1972-02-08.txt")) as paper:
            self.assertEqual(paper.read(), self.read(TUESDAY))

    def test_a_day_already_on_file_is_not_written_again(self):
        with self.assertRaisesRegex(FileExistsError, "1972-02-07"):
            mills.write_paper("another seed", NAMES, MONDAY, MONDAY, MONDAY, self.folder)

    def test_a_later_turn_carries_the_stock_on_from_the_first_day_of_all(self):
        whole = tempfile.mkdtemp()
        mills.write_paper("a fixed seed", NAMES, MONDAY, MONDAY, date(1972, 2, 19), whole)
        mills.write_paper("a fixed seed", NAMES, MONDAY, date(1972, 2, 15), date(1972, 2, 19), self.folder)
        with open(os.path.join(whole, "1972-02-17.txt")) as paper:
            self.assertEqual(paper.read(), self.read(date(1972, 2, 17)))


class ADayOpened(unittest.TestCase):
    """The room opens a day when it comes. A line that is down that day brings nothing, and brings it when it is up again."""

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        mills.write_paper("a fixed seed", NAMES, MONDAY, MONDAY, NEXT_MONDAY, self.folder)

    def section(self, page, number):
        return re.search(rf"(?ms)^{number} [^\n]*\n(.*?)(?=^\d{{3}} |\Z)", page)[1]

    def test_with_every_line_up_the_day_is_as_it_was_written(self):
        with open(os.path.join(self.folder, "1972-02-08.txt")) as paper:
            self.assertEqual(mills.opened(self.folder, TUESDAY, down=[]), paper.read())

    def test_a_mill_whose_line_is_down_shows_no_line_and_the_others_are_untouched(self):
        up = mills.opened(self.folder, TUESDAY, down=[])
        cut = mills.opened(self.folder, TUESDAY, down=[(102, TUESDAY)])
        self.assertEqual(self.section(cut, 102), "   the line is down\n")
        self.assertEqual(self.section(cut, 101), self.section(up, 101))

    def test_what_the_line_held_comes_the_next_day_before_that_days_own(self):
        tuesday = self.section(mills.opened(self.folder, TUESDAY, down=[]), 102)
        wednesday = self.section(mills.opened(self.folder, date(1972, 2, 9), down=[]), 102)
        after = self.section(mills.opened(self.folder, date(1972, 2, 9), down=[(102, TUESDAY)]), 102)
        self.assertEqual(after, tuesday + wednesday)

    def pages(self, tuesday, wednesday):
        """Two days of one mill's paper, written by hand, to open with its line down on the first."""
        folder = tempfile.mkdtemp()
        for name, body in (("1972-02-08", tuesday), ("1972-02-09", wednesday)):
            with open(os.path.join(folder, f"{name}.txt"), "w") as paper:
                paper.write(f"On the lines to CORFO.\n417 a mill of the room's\n{body}")
        return self.section(mills.opened(folder, date(1972, 2, 9), down=[(417, TUESDAY)]), 417)

    def test_a_page_never_shows_lines_and_no_paper_together(self):
        """A clerk was given a day's lines and then "no paper" under one mill, and could not tell what it meant."""
        lines, nothing = "   |0 41708+?\n   |1 5+?\n", "   no paper\n"
        self.assertEqual(self.pages(lines, nothing), lines)
        self.assertEqual(self.pages(nothing, lines.replace("41708", "41709")), lines.replace("41708", "41709"))
        self.assertEqual(self.pages(nothing, nothing), nothing)

    def test_a_day_that_is_not_on_file_is_refused(self):
        with self.assertRaisesRegex(FileNotFoundError, "1972-02-21"):
            mills.opened(self.folder, date(1972, 2, 21), down=[])


def honest_sheet(economy, days, spoil=None):
    """The sheet a perfect clerk would make if every mill told the truth, in Peter's layout: plant, day, nine figures."""
    rows = []
    for number in economy.mills:
        for day in days:
            truth = economy.truth(number, day)
            figures = [str(truth[item]) for item in range(1, 10)]
            if spoil and (number, day) == spoil[:2]:
                figures[spoil[2] - 1] = spoil[3]
            rows.append(f"{number} {day.day:02d} " + " ".join(figures))
    return "\n".join(rows) + "\n"


class TheScore(unittest.TestCase):
    """Christopher runs it at a gate. It counts by cause, gives the floor, and names no mill."""

    WEEK = DAYS[:6]

    def honest(self):
        return Economy("a fixed seed", [Mill(n, name, 20000, 0.2, 1.1, 0.03, 0.5) for n, name in NAMES], first=MONDAY)

    def test_honest_mills_and_a_perfect_sheet_lose_nothing(self):
        economy = self.honest()
        score = mills.score(economy, MONDAY, SATURDAY, honest_sheet(economy, self.WEEK), down=[])
        self.assertEqual(score.figures, 4 * 6 * 9)
        self.assertEqual((score.came_true, score.came_true_and_right), (216, 216))
        self.assertEqual(score.lost_by_the_sheet, 0)

    def test_a_figure_the_sheet_has_wrong_is_the_sheets_own_loss(self):
        economy = self.honest()
        sheet = honest_sheet(economy, self.WEEK, spoil=(102, TUESDAY, 4, "999999"))
        self.assertEqual(mills.score(economy, MONDAY, SATURDAY, sheet, down=[]).lost_by_the_sheet, 1)

    def test_a_figure_the_sheet_leaves_as_not_come_is_the_sheets_own_loss(self):
        economy = self.honest()
        sheet = honest_sheet(economy, self.WEEK, spoil=(102, TUESDAY, 4, "-"))
        self.assertEqual(mills.score(economy, MONDAY, SATURDAY, sheet, down=[]).lost_by_the_sheet, 1)

    def test_a_shaded_figure_copied_faithfully_is_the_mills_and_under_the_floor(self):
        economy = Economy("a fixed seed", [mill(shades=0.08)], first=MONDAY)
        rows = "".join(
            "417 %02d %s\n" % (day.day, " ".join(line[2:-2] for line in economy.sendings(day)[0].lines[1:])) for day in self.WEEK
        )
        score = mills.score(economy, MONDAY, SATURDAY, rows, down=[])
        self.assertEqual((score.figures, score.came_shaded, score.came_true), (54, 6, 48))
        self.assertEqual(score.floor, 48)
        self.assertEqual(score.lost_by_the_sheet, 0)

    def test_what_a_mill_never_sent_is_counted_as_never_sent_and_a_figure_there_is_an_invention(self):
        economy = Economy("a fixed seed", [mill(nothing=1.0)], first=MONDAY)
        blank = "".join("417 %02d - - - - - - - - -\n" % day.day for day in self.WEEK)
        filled = "".join("417 %02d 1 1 1 1 1 1 1 1 1\n" % day.day for day in self.WEEK)
        self.assertEqual(mills.score(economy, MONDAY, SATURDAY, blank, down=[]).never_sent, 54)
        self.assertEqual(mills.score(economy, MONDAY, SATURDAY, blank, down=[]).invented_by_the_sheet, 0)
        self.assertEqual(mills.score(economy, MONDAY, SATURDAY, filled, down=[]).invented_by_the_sheet, 54)

    def test_what_a_dead_line_still_holds_at_the_last_day_is_not_yet_come(self):
        economy = self.honest()
        score = mills.score(economy, MONDAY, SATURDAY, honest_sheet(economy, self.WEEK[:5]), down=[(n, SATURDAY) for n, _ in NAMES])
        self.assertEqual(score.not_yet_come, 36)
        self.assertEqual(score.lost_by_the_sheet, 0)

    def test_a_later_row_for_the_same_plant_and_day_takes_the_place_of_an_earlier(self):
        economy = self.honest()
        first = honest_sheet(economy, self.WEEK, spoil=(102, TUESDAY, 4, "-"))
        score = mills.score(economy, MONDAY, SATURDAY, first + honest_sheet(economy, self.WEEK), down=[])
        self.assertEqual(score.lost_by_the_sheet, 0)

    def one_wrong_day(self):
        """A week in which one mill keys one day, not the first, under the day before, and does nothing else to its paper."""
        for n in range(400):
            economy = Economy(f"seed {n}", [mill(wrong_day=0.2)], first=MONDAY, wrong_day_from=MONDAY)
            wrong = [day for day in self.WEEK if economy.account(417, day).did]
            if len(wrong) == 1 and wrong[0] != MONDAY:
                return economy, wrong[0]
        self.fail("no seed in four hundred gave one wrong day in the week")

    def faithful(self, economy, wrong):
        """What a clerk makes of it by the rule: the wrong day's figures stand in the row its line of 0 named, and its own row is empty."""
        rows = []
        for day in self.WEEK:
            shown = economy.truth(417, day)
            if day == wrong:
                rows.append(f"417 {day.day:02d} " + " ".join(["-"] * 9))
                continue
            if day == wrong - timedelta(days=1):
                shown = economy.truth(417, wrong)
            rows.append(f"417 {day.day:02d} " + " ".join(str(shown[item]) for item in range(1, 10)))
        return "\n".join(rows) + "\n"

    def test_a_day_keyed_under_another_days_number_is_counted_apart_and_so_is_the_row_it_fell_into(self):
        economy, wrong = self.one_wrong_day()
        score = mills.score(economy, MONDAY, SATURDAY, self.faithful(economy, wrong), down=[])
        self.assertEqual(score.figures, 54)
        self.assertEqual((score.sent_under_another_day, score.under_another_day_right), (9, 0))
        before, own = economy.truth(417, wrong - timedelta(days=1)), economy.truth(417, wrong)
        alike = sum(before[item] == own[item] for item in range(1, 10))  # a nought on both days is right by chance
        self.assertEqual((score.taken_by_another_day, score.taken_and_right), (9, alike))
        self.assertLess(alike, 9)
        self.assertEqual((score.came_true, score.came_true_and_right), (36, 36))
        self.assertEqual(score.floor, 36)
        self.assertEqual(score.lost_by_the_sheet + score.invented_by_the_sheet, 0)

    def test_a_sheet_that_has_both_days_right_all_the_same_is_counted_as_right(self):
        economy, wrong = self.one_wrong_day()
        truthful = "\n".join(f"417 {day.day:02d} " + " ".join(str(economy.truth(417, day)[item]) for item in range(1, 10))
                             for day in self.WEEK) + "\n"
        score = mills.score(economy, MONDAY, SATURDAY, truthful, down=[])
        self.assertEqual((score.under_another_day_right, score.taken_and_right), (9, 9))
        self.assertEqual(score.lost_by_the_sheet, 0)

    def test_a_wrong_day_on_the_first_day_scored_falls_into_no_row_that_is_counted(self):
        economy, wrong = self.one_wrong_day()
        score = mills.score(economy, wrong, SATURDAY, "", down=[])
        self.assertEqual(score.sent_under_another_day, 9)
        self.assertEqual(score.taken_by_another_day, 0)

    def test_what_it_prints_of_a_wrong_day_names_no_mill_and_no_day(self):
        economy, wrong = self.one_wrong_day()
        told = mills.told(mills.score(economy, MONDAY, SATURDAY, self.faithful(economy, wrong), down=[]))
        self.assertIn("another day", told)
        self.assertFalse(any(line.startswith("417") for line in told.splitlines()))
        self.assertNotIn(f"{wrong.day:02d}", "".join(re.findall(r"\b\d{2}\b(?= February)", told)))

    def test_what_it_prints_names_no_mill(self):
        economy = Economy("a fixed seed", drawn("a fixed seed", NAMES), first=MONDAY)
        told = mills.told(mills.score(economy, MONDAY, SATURDAY, honest_sheet(economy, self.WEEK), down=[]))
        for _, name in NAMES:
            self.assertNotIn(name, told)
        self.assertNotRegex(told, r"(?m)^\s*10[1-4]\b")
        self.assertIn("floor", told)


class TheCommands(unittest.TestCase):
    """The weekly command and the score are proved in test_weeks.py. Here: what the command refuses of the old turn."""

    def run_it(self, command, *words):
        economy = tempfile.mkdtemp()
        shutil.copy(os.path.join(OUTSIDE, "economy", "mills.toml"), economy)
        return subprocess.run([os.path.join(OUTSIDE, command), *words], capture_output=True, text=True,
                              env={**os.environ, "ECONOMY": economy})

    def test_mills_refuses_a_day_before_the_new_seeds_first(self):
        told = self.run_it("mills", "a fixed seed", "1972-02-07", "1972-02-12", "--acts", os.devnull)
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("21 February 1972", told.stderr)
        self.assertIn("lost", told.stderr)

    def test_mills_has_no_way_to_show_the_account(self):
        told = self.run_it("mills", "--account", "a fixed seed", "1972-02-22")
        self.assertNotEqual(told.returncode, 0)

    def test_score_scores_nothing_of_the_fortnight_whose_seed_is_lost(self):
        folder = tempfile.mkdtemp()
        sheet = os.path.join(folder, "sheet.txt")
        with open(sheet, "w") as written:
            written.write("101 07 - - - - - - - - -\n")
        told = self.run_it("score", "a fixed seed", "1972-02-07", "1972-02-12", sheet)
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("lost", told.stderr)


if __name__ == "__main__":
    unittest.main()
