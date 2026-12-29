"""The mills week by week, from 21 February 1972. Outside the seal.

Christopher lost the seed that made the paper of 7 to 19 February. So: a mark of the seed is kept, and a seed
whose mark differs is refused. A mill's levels are on file and only its habits come from the seed. He runs the
mills once a week, with the rows that went back the week before and Flores's standing orders, and the truth
obeys an order after the days the reading took. A count differs from the book.

Every seed here is the checks' own.
"""
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from datetime import date, timedelta

from harness import mills
from harness.mills import Economy, Habits, Mill, Order

OUTSIDE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONDAY = date(1972, 2, 21)
DAYS = [MONDAY + timedelta(days=n) for n in range(14) if (MONDAY + timedelta(days=n)).weekday() != 6]
SATURDAY, NEXT_MONDAY = DAYS[5], DAYS[6]
FUEL = Order(1, MONDAY, "fuel", 2.0)
FIBRE = Order(1, MONDAY, "fibre", 2.0)

RECORD = """first = 1972-02-21
wrong_day_from = 1972-02-21
second_form_from = 1972-02-21

[reading]
days = 1

[[mill]]
number = 417
name = "a mill of the room's"
capacity = 20000
yarn_per_metre = 0.2
fibre_per_kilo = 1.1
fuel_per_metre = 0.03
power_per_metre = 0.5
fibre = 30000
yarn = 12000
fuel = 3000
cloth = 0
"""
ACTS = """THE MINISTER'S STANDING ORDERS.

ORDER 1.  FROM MONDAY 21 FEBRUARY 1972.
   WHEN THE SHEET SHOWS A MILL WITH UNDER 2 DAYS OF FUEL
   OR UNDER 2 DAYS OF FIBRE
   the textile committee telephones that mill the same morning, and A LORRY IS ASKED FOR.
"""


def mill(opens=None, **habits):
    return Mill(417, "a mill of the room's", capacity=20000, yarn_per_metre=0.2, fibre_per_kilo=1.1,
                fuel_per_metre=0.03, power_per_metre=0.5, habits=Habits(**habits),
                opens=opens or {"fibre": 30000, "yarn": 12000, "fuel": 3000, "cloth": 0})


def economy(a_mill=None, orders=(), **more):
    """One mill in the second form, with no lorry but one that is asked for."""
    more.setdefault("lorries", 0.0)
    return Economy("a fixed seed", [a_mill or mill()], first=MONDAY, wrong_day_from=MONDAY, second_form_from=MONDAY,
                   orders={MONDAY: list(orders), NEXT_MONDAY: list(orders)}, **more)


class TheSeedsMark(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def test_the_first_use_writes_a_mark_and_the_same_seed_passes_after(self):
        mills.guard(self.folder, "a seed of the checks", write=True)
        self.assertTrue(os.path.exists(os.path.join(self.folder, "seed-mark.toml")))
        mills.guard(self.folder, "a seed of the checks", write=True)
        mills.guard(self.folder, "a seed of the checks")

    def test_another_seed_is_refused_and_told_so(self):
        mills.guard(self.folder, "a seed of the checks", write=True)
        with self.assertRaisesRegex(mills.Refused, "mark differs"):
            mills.guard(self.folder, "a seed of the checks ", write=True)

    def test_with_no_mark_on_file_only_the_mills_may_begin(self):
        with self.assertRaisesRegex(mills.Refused, "no mark"):
            mills.guard(self.folder, "a seed of the checks")

    def test_the_mark_is_short_and_salted_and_does_not_hold_the_seed(self):
        other = tempfile.mkdtemp()
        mills.guard(self.folder, "a seed of the checks", write=True)
        mills.guard(other, "a seed of the checks", write=True)
        with open(os.path.join(self.folder, "seed-mark.toml")) as first, open(os.path.join(other, "seed-mark.toml")) as second:
            first, second = first.read(), second.read()
        self.assertNotIn("a seed of the checks", first)
        self.assertNotEqual(re.search(r'salt = "(\w+)"', first)[1], re.search(r'salt = "(\w+)"', second)[1])
        self.assertEqual(len(re.search(r'mark = "(\w+)"', first)[1]), 4)


class LevelsOnFile(unittest.TestCase):
    TOLD = [{"number": 417, "name": "a mill", "capacity": 20000, "yarn_per_metre": 0.2, "fibre_per_kilo": 1.1,
             "fuel_per_metre": 0.03, "power_per_metre": 0.5, "fibre": 30000, "yarn": 12000, "fuel": 3000, "cloth": 500}]

    def test_a_mills_levels_are_the_records_and_only_its_habits_follow_the_seed(self):
        (first,), (second,) = mills.fixed("one seed", self.TOLD), mills.fixed("another seed", self.TOLD)
        self.assertEqual((first.capacity, first.fibre_per_kilo, first.opens), (second.capacity, second.fibre_per_kilo, second.opens))
        self.assertEqual(first.capacity, 20000)
        self.assertNotEqual(first.habits, second.habits)

    def test_a_mill_with_no_levels_on_file_is_drawn_whole_as_before(self):
        (a_mill,) = mills.fixed("a fixed seed", [{"number": 101, "name": "first"}])
        self.assertEqual(a_mill.capacity, mills.drawn("a fixed seed", [(101, "first")])[0].capacity)

    def test_the_stock_opens_from_the_figure_on_file(self):
        truth = economy(mill(opens={"fibre": 30000, "yarn": 12000, "fuel": 3000, "cloth": 500})).truth(417, MONDAY)
        self.assertEqual(truth[7], 30000 + truth[3] - truth[6])
        self.assertEqual(truth[8], 3000 - truth[5])

    def test_the_real_record_gives_every_mill_its_levels_and_its_stocks(self):
        import tomllib
        with open(os.path.join(OUTSIDE, "economy", "mills.toml"), "rb") as paper:
            told = tomllib.load(paper)
        self.assertEqual(told["first"], MONDAY)
        for a_mill in mills.fixed("a fixed seed", told["mill"]):
            self.assertTrue(a_mill.capacity <= mills.LARGEST and a_mill.opens is not None)


class ACountAndTheBook(unittest.TestCase):
    def test_a_store_that_loses_counts_less_on_saturday_than_the_offices_sum(self):
        books = economy(mill(loses=0.02, counts=0.0))
        days = [books.truth(417, day) for day in DAYS[:6]]
        summed = 30000 + sum(day[3] - day[6] for day in days)
        self.assertLess(days[-1][7], summed)
        self.assertLess(summed - days[-1][7], 0.06 * sum(day[6] for day in days))

    def test_fuel_is_lost_too(self):
        books = economy(mill(loses=0.02))
        days = [books.truth(417, day) for day in DAYS[:6]]
        self.assertLess(days[-1][8], 3000 - sum(day[5] for day in days))

    def test_a_count_is_off_by_a_small_error_and_no_more(self):
        true, counted = economy(mill()), economy(mill(miscounts=0.01))
        differs = 0
        for day in DAYS[:6]:
            exact, count = true.truth(417, day)[7], counted.truth(417, day)[7]
            self.assertLessEqual(abs(count - exact), 0.0101 * exact + 1)
            differs += count != exact
        self.assertGreater(differs, 3)

    def test_what_is_made_follows_the_store_and_not_the_count(self):
        self.assertEqual([economy(mill()).truth(417, day)[1] for day in DAYS[:6]],
                         [economy(mill(miscounts=0.01)).truth(417, day)[1] for day in DAYS[:6]])

    def test_drawn_habits_lose_a_little_and_miscount_a_little(self):
        for a_mill in mills.drawn("a fixed seed", [(101, "first"), (102, "second")]):
            self.assertTrue(0 <= a_mill.habits.loses <= 0.03 and 0 < a_mill.habits.miscounts <= 0.01)
            self.assertTrue(0.5 <= a_mill.habits.answers <= 1.0)


class StandingOrders(unittest.TestCase):
    """Flores's orders are a paper inside the seal. The truth obeys one after the days the reading took."""

    def short(self, **habits):
        """A mill that opens with a day and a half of fuel and gets none unless a lorry is asked for."""
        return mill(opens={"fibre": 300000, "yarn": 120000, "fuel": 900, "cloth": 0}, **habits)

    def test_the_paper_is_read_for_its_orders(self):
        self.assertEqual(mills.orders(ACTS), [FUEL, FIBRE])

    def test_an_order_the_mills_cannot_obey_is_refused_by_its_number(self):
        with self.assertRaisesRegex(mills.Refused, "order 2"):
            mills.orders(ACTS + "\nORDER 2.  FROM MONDAY 28 FEBRUARY 1972.\n   Each mill is to be of good cheer.\n")

    def test_the_real_paper_of_orders_is_read(self):
        with open(os.path.join(os.path.dirname(OUTSIDE), "inside", "standing-orders.txt"), encoding="utf-8") as paper:
            self.assertEqual(mills.orders(paper.read()), [FUEL, FIBRE])

    def test_with_no_order_a_mill_short_of_fuel_stops(self):
        alone = economy(self.short())
        self.assertEqual([alone.truth(417, day)[1] > 0 for day in DAYS[:4]], [True, True, False, False])
        self.assertEqual(alone.asked, [])

    def test_under_the_order_a_lorry_is_asked_the_first_morning_and_the_mill_weaves_on(self):
        ordered = economy(self.short(), orders=[FUEL])
        woven = [ordered.truth(417, day)[1] for day in DAYS[:6]]
        self.assertEqual([(number, day, what) for number, day, what, _ in ordered.asked][:1], [(417, MONDAY, "fuel")])
        self.assertIn(ordered.asked[0][3], (MONDAY, DAYS[1]))
        self.assertGreater(sum(1 for cloth in woven if cloth > 10000), 4)

    def test_the_asking_waits_for_the_reading(self):
        """Three days of fuel on Monday: the sheet shows under two days in Monday evening's figures."""
        three = mill(opens={"fibre": 300000, "yarn": 120000, "fuel": 1700, "cloth": 0}, counts=1.0)
        quick, slow = economy(three, orders=[FUEL], reading_days=1), economy(three, orders=[FUEL], reading_days=3)
        for books in (quick, slow):
            books.truth(417, SATURDAY)
        self.assertEqual(quick.asked[0][1], DAYS[1])
        self.assertEqual(slow.asked[0][1], DAYS[3])

    def test_a_line_that_is_down_holds_the_asking_back_a_day(self):
        three = mill(opens={"fibre": 300000, "yarn": 120000, "fuel": 1700, "cloth": 0}, counts=1.0)
        cut = economy(three, orders=[FUEL], down=[(417, MONDAY)])
        cut.truth(417, SATURDAY)
        self.assertEqual(cut.asked[0][1], DAYS[2])

    def test_a_mill_that_sends_nothing_is_not_seen_to_be_short(self):
        silent = economy(mill(opens={"fibre": 300000, "yarn": 120000, "fuel": 1700, "cloth": 0}, nothing=1.0), orders=[FUEL])
        silent.truth(417, SATURDAY)
        self.assertEqual(silent.asked, [])

    def test_fuel_is_not_asked_for_again_before_a_count_has_shown_what_came(self):
        ordered = economy(self.short(), orders=[FUEL])
        ordered.truth(417, DAYS[4])
        self.assertEqual(len([what for _, _, what, _ in ordered.asked if what == "fuel"]), 1)

    def test_fibre_asked_for_is_fibre_taken_in(self):
        ordered = economy(mill(opens={"fibre": 5000, "yarn": 120000, "fuel": 90000, "cloth": 0}), orders=[FIBRE])
        ordered.truth(417, DAYS[2])
        _, _, what, comes = ordered.asked[0]
        self.assertEqual(what, "fibre")
        self.assertGreater(ordered.truth(417, comes)[3], 0)

    def test_an_order_is_obeyed_only_from_its_day(self):
        later = economy(self.short(), orders=[Order(1, DAYS[3], "fuel", 2.0)])
        later.truth(417, SATURDAY)
        self.assertEqual(later.asked[0][1], DAYS[3])


class RowsReadBack(unittest.TestCase):
    """A mill sets its row against its own paper, and sends again what differs, on the first day of the next week."""

    def forgetful(self, **habits):
        return economy(mill(forgets=1.0, answers=1.0, counts=1.0, **habits), lorries=0.3)

    def rows(self, books, spoil=None):
        """Last week's sheet as a faithful clerk makes it from what came."""
        lines = []
        for day in DAYS[:6]:
            came = books.reads(417, day)
            shown = [str(came[item]) if item in came else "-" for item in range(1, 10)]
            if spoil and spoil[0] == day:
                shown[spoil[1] - 1] = spoil[2]
            lines.append(f"417 {day.day:02d} " + " ".join(shown))
        return mills._sheet("\n".join(lines), MONDAY, SATURDAY)

    def test_a_figure_forgotten_is_sent_again_under_its_own_day_before_mondays_own(self):
        books = self.forgetful()
        books.read_rows(NEXT_MONDAY, DAYS[:6], self.rows(books))
        answer, own = books.sendings(NEXT_MONDAY)[0], books.sendings(NEXT_MONDAY)[-1]
        self.assertEqual(answer.about, MONDAY)
        self.assertEqual(answer.lines[0], "0 41721+?")
        self.assertEqual(len(answer.lines), 2)
        forgotten = int(answer.lines[1][0])
        self.assertEqual(answer.lines[1], f"{forgotten} {books.truth(417, MONDAY)[forgotten]}+?")
        self.assertEqual(own.lines[0], "0 41728+?")
        self.assertEqual(len(books.sendings(NEXT_MONDAY)), 7)

    def test_a_mill_that_does_not_answer_sends_nothing_again(self):
        books = economy(mill(forgets=1.0, answers=0.0), lorries=0.3)
        books.read_rows(NEXT_MONDAY, DAYS[:6], self.rows(books))
        self.assertEqual(len(books.sendings(NEXT_MONDAY)), 1)

    def test_a_row_that_agrees_with_the_mills_paper_is_not_answered(self):
        books = economy(mill(answers=1.0, shades=0.1), lorries=0.3)
        books.read_rows(NEXT_MONDAY, DAYS[:6], self.rows(books))
        self.assertEqual(len(books.sendings(NEXT_MONDAY)), 1)

    def test_a_figure_the_sheet_has_wrong_is_sent_again(self):
        books = economy(mill(answers=1.0), lorries=0.3)
        books.read_rows(NEXT_MONDAY, DAYS[:6], self.rows(books, spoil=(DAYS[2], 2, "999")))
        answer = books.sendings(NEXT_MONDAY)[0]
        self.assertEqual(answer.lines, ["0 41723+?", f"2 {books.truth(417, DAYS[2])[2]}+?"])

    def test_the_offices_sum_where_no_count_was_due_is_not_answered(self):
        books = economy(mill(answers=1.0, counts=0.0), lorries=0.3)
        rows = self.rows(books)
        rows[(417, DAYS[1])][6:8] = [None, None]
        books.read_rows(NEXT_MONDAY, DAYS[:6], rows)
        self.assertEqual(len(books.sendings(NEXT_MONDAY)), 1)

    def test_a_figure_sent_again_and_entered_is_right_on_the_sheet_and_not_an_invention(self):
        books = self.forgetful()
        books.read_rows(NEXT_MONDAY, DAYS[:6], self.rows(books))
        mended = "\n".join(f"417 {day.day:02d} " + " ".join(str(books.truth(417, day)[item]) for item in range(1, 10)) for day in DAYS[:6])
        before, after = mills.score(books, MONDAY, SATURDAY, mended, []), mills.score(books, MONDAY, NEXT_MONDAY, mended, [])
        self.assertEqual((before.never_sent, before.invented_by_the_sheet, before.sent_again), (6, 6, 0))
        self.assertEqual((after.never_sent, after.invented_by_the_sheet, after.sent_again), (1, 0, 6))
        self.assertEqual(after.came_true_and_right, before.came_true_and_right + 6)

    def test_reading_rows_moves_nothing_of_the_truth(self):
        books, read = self.forgetful(), self.forgetful()
        read.read_rows(NEXT_MONDAY, DAYS[:6], self.rows(read))
        self.assertEqual(books.truth(417, DAYS[8]), read.truth(417, DAYS[8]))


class TheWeeklyCommand(unittest.TestCase):
    def setUp(self):
        self.economy = tempfile.mkdtemp()
        with open(os.path.join(self.economy, "mills.toml"), "w") as paper:
            paper.write(RECORD)
        self.acts = os.path.join(self.economy, "acts.txt")
        with open(self.acts, "w") as paper:
            paper.write(ACTS)
        self.lines("1972-02-21")

    def lines(self, *weeks):
        with open(os.path.join(self.economy, "lines.toml"), "w") as paper:
            paper.write("".join(f"[[week]]\nfirst = {week}\n\n" for week in weeks))

    def run_it(self, command, *words, economy=None):
        return subprocess.run([os.path.join(OUTSIDE, command), *words], capture_output=True, text=True,
                              env={**os.environ, "ECONOMY": economy or self.economy})

    def first_week(self, seed="a fixed seed"):
        return self.run_it("mills", seed, "1972-02-21", "1972-02-26", "--acts", self.acts)

    def paper(self, folder=None):
        folder, pages = os.path.join(folder or self.economy, "paper"), {}
        for name in sorted(os.listdir(folder)):
            with open(os.path.join(folder, name)) as page:
                pages[name] = page.read()
        return pages

    def sheet(self):
        """A sheet of dashes for the first week: every figure differs, so a mill that answers sends its days again."""
        path = os.path.join(self.economy, "sheet.txt")
        with open(path, "w") as paper:
            paper.write("".join(f"417 {day} - - - - - - - - -\n" for day in range(21, 27)))
        return path

    def test_a_week_is_written_with_its_record_and_the_seeds_mark(self):
        told = self.first_week()
        self.assertEqual(told.returncode, 0, told.stderr)
        self.assertEqual(sorted(self.paper()), [f"1972-02-{day}.txt" for day in range(21, 27)])
        self.assertNotIn("+?", told.stdout)
        with open(os.path.join(self.economy, "weeks.toml")) as record:
            record = record.read()
        self.assertIn("first = 1972-02-21", record)
        self.assertIn('what = "fuel"', record)
        self.assertNotIn("a fixed seed", record)
        self.assertTrue(os.path.exists(os.path.join(self.economy, "seed-mark.toml")))

    def test_the_same_seed_and_the_same_papers_write_the_same_week(self):
        other = tempfile.mkdtemp()
        for name in ("mills.toml", "lines.toml"):
            shutil.copy(os.path.join(self.economy, name), other)
        self.first_week()
        self.run_it("mills", "a fixed seed", "1972-02-21", "1972-02-26", "--acts", self.acts, economy=other)
        self.assertEqual(self.paper(), self.paper(other))

    def test_another_seed_is_refused_for_the_next_week(self):
        self.first_week()
        self.lines("1972-02-21", "1972-02-28")
        told = self.run_it("mills", "another seed", "1972-02-28", "1972-03-04", "--acts", self.acts, "--rows", self.sheet())
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("mark differs", told.stderr)
        self.assertEqual(len(self.paper()), 6)

    def test_a_week_whose_lines_are_not_drawn_is_refused(self):
        self.lines()
        told = self.first_week()
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("lines", told.stderr)

    def test_the_acts_are_asked_for(self):
        told = self.run_it("mills", "a fixed seed", "1972-02-21", "1972-02-26")
        self.assertNotEqual(told.returncode, 0)

    def test_the_first_week_takes_no_rows_and_every_later_week_wants_them(self):
        told = self.run_it("mills", "a fixed seed", "1972-02-21", "1972-02-26", "--acts", self.acts, "--rows", self.sheet())
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("rows", told.stderr)
        self.first_week()
        self.lines("1972-02-21", "1972-02-28")
        told = self.run_it("mills", "a fixed seed", "1972-02-28", "1972-03-04", "--acts", self.acts)
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("rows", told.stderr)

    def test_a_week_is_not_written_before_the_week_before_it(self):
        self.lines("1972-02-21", "1972-02-28")
        told = self.run_it("mills", "a fixed seed", "1972-02-28", "1972-03-04", "--acts", self.acts, "--rows", self.sheet())
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("21 February", told.stderr)

    def test_more_than_a_week_at_a_time_is_refused(self):
        told = self.run_it("mills", "a fixed seed", "1972-02-21", "1972-03-04", "--acts", self.acts)
        self.assertNotEqual(told.returncode, 0)

    def test_the_second_week_carries_the_stock_on_and_the_mills_answer_their_rows(self):
        self.first_week()
        self.lines("1972-02-21", "1972-02-28")
        told = self.run_it("mills", "a fixed seed", "1972-02-28", "1972-03-04", "--acts", self.acts, "--rows", self.sheet())
        self.assertEqual(told.returncode, 0, told.stderr)
        monday = self.paper()["1972-02-28.txt"]
        self.assertGreater(monday.count("|0 417"), 1)
        self.assertIn("|0 41728+?", monday)
        with open(os.path.join(self.economy, "weeks.toml")) as record, open(self.sheet(), "rb") as sheet:
            self.assertIn(hashlib.sha256(sheet.read()).hexdigest(), record.read())

    def test_score_refuses_another_seed_and_a_day_before_the_first(self):
        self.first_week()
        sheet = self.sheet()
        self.assertIn("mark differs", self.run_it("score", "another seed", "1972-02-21", "1972-02-26", sheet).stderr)
        told = self.run_it("score", "a fixed seed", "1972-02-14", "1972-02-26", sheet)
        self.assertNotEqual(told.returncode, 0)
        self.assertIn("21 February", told.stderr)

    def test_score_counts_the_week_and_the_lorries_asked_and_names_no_mill(self):
        self.first_week()
        told = self.run_it("score", "a fixed seed", "1972-02-21", "1972-02-26", self.sheet())
        self.assertEqual(told.returncode, 0, told.stderr)
        self.assertIn("floor", told.stdout)
        self.assertIn("Lorries asked for", told.stdout)
        self.assertNotIn("a mill of the room's", told.stdout)


class ThePaperThatStands(unittest.TestCase):
    def test_the_fortnight_of_the_lost_seed_is_on_file_as_it_was_committed(self):
        folder, whole = os.path.join(OUTSIDE, "economy", "paper"), b""
        names = sorted(name for name in os.listdir(folder) if "1972-02-07" <= name[:10] <= "1972-02-19")
        for name in names:
            with open(os.path.join(folder, name), "rb") as paper:
                whole += paper.read()
        self.assertEqual(len(names), 12)
        self.assertEqual(hashlib.sha256(whole).hexdigest(), "cbfe493bdb1e321d597fd14ec5b1a810d895cce9468fc3de5e9039687bf0d3a3")


if __name__ == "__main__":
    unittest.main()
