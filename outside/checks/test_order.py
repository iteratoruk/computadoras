"""An order is checked against the parts catalogue before it goes to the courier. Outside the seal.

Each line must name a catalogue part, and the part must be on sale by the
week of the order. The check reads Peter's list as he wrote it and changes
nothing in it.
"""
import os
import tempfile
import unittest

from harness.order import admissions, refusals, units

THE_FIRST_WEEK = 1
A_WEEK_IN_PHASE_2 = 60


def an_order(*lines):
    """Peter's list, as he lays it out: quantity, part, each, dollars, where the price was read."""
    paper = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="ascii")
    paper.write("ORDER. FOR THE COURIER.\n\n  QTY  PART                         EACH    DOLLARS   PRICE   USED  SPARE\n\n")
    paper.write("\n".join(lines) + "\n")
    paper.close()
    return paper.name


class ALineOfAnOrder(unittest.TestCase):
    def refused(self, line, week):
        paper = an_order(line)
        try:
            return [(refusal.part, refusal.reason) for refusal in refusals(paper, week)]
        finally:
            os.unlink(paper)

    def test_a_catalogue_part_on_sale_that_week_is_passed(self):
        self.assertEqual(self.refused("    2  4004                       100.00     200.00   EDN        1      1", THE_FIRST_WEEK), [])

    def test_a_prom_is_a_catalogue_part(self):
        self.assertEqual(self.refused("    3  1702                       200.00     600.00   EL         2      1", THE_FIRST_WEEK), [])

    def test_a_part_may_carry_a_description_after_its_name(self):
        self.assertEqual(self.refused("    2  1N746A zener, 3.3 V           .60       1.20   est        1      1", THE_FIRST_WEEK), [])

    def test_a_line_that_comes_to_less_than_a_dollar_is_read(self):
        self.assertEqual(self.refused("    1  7400                          .77        .77   AL", THE_FIRST_WEEK), [])

    def test_a_part_the_catalogue_does_not_hold_is_refused(self):
        self.assertEqual(
            self.refused("    1  Z80                         20.00      20.00   est        1      0", THE_FIRST_WEEK),
            [("Z80", "not in the parts catalogue")],
        )

    def test_a_part_is_refused_before_its_first_week_on_sale(self):
        line = "    1  1702A                       70.00      70.00   est        1      0"
        self.assertEqual(self.refused(line, THE_FIRST_WEEK), [("1702A", "not on sale before week 47")])
        self.assertEqual(self.refused(line, A_WEEK_IN_PHASE_2), [])

    def test_a_longer_number_is_not_taken_for_a_shorter_one(self):
        self.assertEqual(
            self.refused("    1  17024                        1.00       1.00   est        1      0", THE_FIRST_WEEK),
            [("17024", "not in the parts catalogue")],
        )

    def test_a_class_of_part_with_no_type_number_is_a_catalogue_part(self):
        self.assertEqual(self.refused("    2  crystal, 5.000 MHz, series   6.00      12.00   est        1      1", THE_FIRST_WEEK), [])

    def test_a_lot_is_an_order_line_of_a_class(self):
        self.assertEqual(self.refused("    1  lot: resistors               6.00       6.00   est", THE_FIRST_WEEK), [])

    def test_a_regulator_admitted_on_peters_asking_is_a_catalogue_part(self):
        self.assertEqual(self.refused("    2  LM309K                       6.50      13.00   EL         1      1", THE_FIRST_WEEK), [])
        self.assertEqual(self.refused("    2  723                          1.75       3.50   RE         1      1", THE_FIRST_WEEK), [])

    def test_a_lot_is_refused_when_the_catalogue_does_not_hold_it(self):
        self.assertEqual(
            self.refused("    1  lot: left-handed widgets     6.00       6.00   est", THE_FIRST_WEEK),
            [("lot: left-handed widgets", "not in the parts catalogue")],
        )

    def test_a_line_that_starts_with_a_quantity_and_cannot_be_read_is_refused(self):
        self.assertEqual(
            self.refused("    2  4004   about a hundred dollars each", THE_FIRST_WEEK),
            [("4004   about a hundred dollars each", "the line cannot be read")],
        )

    def test_a_note_under_a_line_is_not_a_line(self):
        paper = an_order(
            "    3  1702                       200.00     600.00   EL         2      1",
            "       EL gives 160 to 200. Booked at 200.",
            "                                           --------",
            "                                             600.00",
        )
        try:
            self.assertEqual(refusals(paper, THE_FIRST_WEEK), [])
        finally:
            os.unlink(paper)


class TheUnitsOfAnOrder(unittest.TestCase):
    """A unit is one piece, and a lot is one unit."""

    def test_each_piece_is_a_unit_and_a_lot_is_one_unit(self):
        paper = an_order(
            "    2  4004                       100.00     200.00   EDN        1      1",
            "    1  lot: resistors               6.00       6.00   est",
        )
        try:
            self.assertEqual(units(paper), ["4004 #1", "4004 #2", "lot: resistors"])
        finally:
            os.unlink(paper)


if __name__ == "__main__":
    unittest.main()


class OrderOne(unittest.TestCase):
    """Five of its lines cannot pass the check. Christopher admitted them by ruling on 21 December 2026."""

    ADMITTED = ["14 pins", "16 pins", "24 pins", "lot: board and wire", "lot: its parts"]

    def test_the_lines_admitted_by_ruling_are_not_refused(self):
        self.assertEqual(refusals("inside/order-1.txt", THE_FIRST_WEEK), [])

    def test_the_check_still_says_which_lines_stand_on_a_ruling(self):
        self.assertEqual(sorted(line.part for line in admissions("inside/order-1.txt", THE_FIRST_WEEK)), self.ADMITTED)

    def test_an_admission_is_for_one_order_and_no_other(self):
        paper = an_order("    5  16 pins                      0.50       2.50   est        5      0")
        try:
            self.assertEqual([line.part for line in refusals(paper, THE_FIRST_WEEK)], ["16 pins"])
            self.assertEqual(admissions(paper, THE_FIRST_WEEK), [])
        finally:
            os.unlink(paper)
