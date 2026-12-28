"""Two builders' papers compared net by net. Outside the seal.

A builder given Peter's sheets writes the wiring he would make as nets: a name
of his own choosing, a colon, and every point on that net. The room writes no
nets of its own. It asks only where two builders, given the same sheets,
joined different points. Each such place is one where the sheets can be read
two ways.

A net is known by the points on it and never by its name. Two builders agree
on a net when each has one net there and the two hold the same points.

No builder's paper is read here. These checks read papers the room made up.
"""
import unittest

from harness import nets


def a_paper(*lines):
    return nets.read("\n".join(["# 1. THE WIRING", "", *lines, "", "# 2. THE QUESTIONS", "1. Why: is R1.1, U9.9 so?"]))


class HowABuildersPaperIsRead(unittest.TestCase):
    def test_a_line_is_a_name_and_the_points_on_that_net(self):
        paper = a_paper("OSC1: U1.1, R1.2, X1.1")
        self.assertEqual(paper.nets, {"OSC1": {"U1.1", "R1.2", "X1.1"}})

    def test_only_the_wiring_is_read_and_not_his_questions(self):
        self.assertEqual(list(a_paper("OSC1: U1.1, R1.2").nets), ["OSC1"])

    def test_a_heading_between_the_nets_is_not_a_net(self):
        self.assertEqual(list(a_paper("**Sheet 1, clock**", "OSC1: U1.1, R1.2").nets), ["OSC1"])

    def test_a_star_marks_a_line_he_decided_himself_and_is_no_point(self):
        paper = a_paper("HI: R3.2, U1.9 *", "OSC1: U1.1, R1.2")
        self.assertEqual(paper.nets["HI"], {"R3.2", "U1.9"})
        self.assertEqual(paper.decided, {"HI"})

    def test_a_lead_left_joined_to_nothing_is_open_and_on_no_net(self):
        paper = a_paper("OSC1: U1.1, R1.2", "OPEN: U1.8, U1.10")
        self.assertEqual(paper.open, {"U1.8", "U1.10"})
        self.assertEqual(list(paper.nets), ["OSC1"])

    def test_a_point_is_the_same_point_however_he_spelled_its_letters(self):
        self.assertEqual(a_paper("n: u5.1, Q1.B, cr6.K").nets, {"n": {"U5.1", "Q1.b", "CR6.k"}})

    def test_a_rail_keeps_the_minus_at_the_head_of_its_name(self):
        self.assertEqual(list(a_paper("-10: U16.12, Q2.e").nets), ["-10"])

    def test_a_net_written_as_an_item_of_a_list_is_still_a_net(self):
        self.assertEqual(list(a_paper("- OSC1: U1.1, R1.2").nets), ["OSC1"])

    def test_a_line_that_is_not_a_net_is_kept_and_told_and_not_dropped(self):
        paper = a_paper("OSC1: U1.1, R1.2", "Note: I would tin the wire first")
        self.assertEqual(list(paper.nets), ["OSC1"])
        self.assertEqual(paper.unread, ["Note: I would tin the wire first"])


class WhereTwoBuildersAgree(unittest.TestCase):
    def test_the_same_joins_under_other_names_and_in_another_order_are_no_difference(self):
        first = a_paper("OSC1: U1.1, R1.2, X1.1", "F5: U1.6, U2.14")
        second = a_paper("clock out: U2.14, U1.6", "N7: X1.1, U1.1, R1.2")
        self.assertEqual(nets.differences(first, second), [])

    def test_a_rail_written_as_the_nets_name_is_the_rail_written_as_a_point(self):
        first = a_paper("+5: U1.14, U2.5")
        second = a_paper("SUPPLY: +5, U1.14, U2.5")
        self.assertEqual(nets.differences(first, second), [])

    def test_a_lead_both_left_open_is_no_difference(self):
        first = a_paper("OSC1: U1.1, R1.2", "OPEN: U1.8")
        second = a_paper("A: U1.1, R1.2", "OPEN: U1.8")
        self.assertEqual(nets.differences(first, second), [])


class WhereTwoBuildersDiffer(unittest.TestCase):
    def test_a_point_one_put_on_another_net_is_one_place_and_names_the_nets_of_both(self):
        first = a_paper("N1: U1.1, U2.3", "N2: U3.4, R1.1", "N3: R1.2, U4.4")
        second = a_paper("X: U1.1, U2.3, U3.4", "Y: R1.1, R1.2, U4.4")
        (place,) = nets.differences(first, second)
        self.assertEqual(place.first, [("N2", ["R1.1", "U3.4"]), ("N3", ["R1.2", "U4.4"]), ("N1", ["U1.1", "U2.3"])])
        self.assertEqual(place.second, [("Y", ["R1.1", "R1.2", "U4.4"]), ("X", ["U1.1", "U2.3", "U3.4"])])

    def test_two_places_far_apart_are_told_apart(self):
        first = a_paper("A: U1.1, U1.2", "B: U1.3, U1.4", "C: U2.1, U2.2", "D: U2.3, U2.4")
        second = a_paper("A: U1.1, U1.2, U1.3, U1.4", "C: U2.1, U2.2, U2.3, U2.4")
        self.assertEqual(len(nets.differences(first, second)), 2)

    def test_a_lead_one_left_open_and_the_other_joined_is_a_difference(self):
        first = a_paper("N1: U1.1, U2.3", "OPEN: U2.4")
        second = a_paper("N1: U1.1, U2.3, U2.4")
        (place,) = nets.differences(first, second)
        self.assertEqual(place.first, [("N1", ["U1.1", "U2.3"]), ("OPEN", ["U2.4"])])
        self.assertEqual(place.second, [("N1", ["U1.1", "U2.3", "U2.4"])])

    def test_a_point_one_never_wrote_is_a_difference(self):
        first = a_paper("N1: U1.1, U2.3")
        second = a_paper("N1: U1.1, U2.3, U2.4", "N2: U1.2, U2.5")
        places = nets.differences(first, second)
        self.assertEqual([place.first for place in places],
                         [[("N1", ["U1.1", "U2.3"]), ("NOT WRITTEN", ["U2.4"])], [("NOT WRITTEN", ["U1.2"]), ("NOT WRITTEN", ["U2.5"])]])

    def test_a_lead_one_left_open_where_the_other_put_a_part_of_his_own_is_a_difference(self):
        first = a_paper("N1: R1.1, Z101.1", "N2: R1.2, U1.1")
        second = a_paper("OPEN: R1.1", "N2: R1.2, U1.1")
        (place,) = nets.differences(first, second)
        self.assertEqual((place.first, place.second), ([("N1", ["R1.1"])], [("OPEN", ["R1.1"])]))


SHEETS = "Z1 is the 5.1 V zener of sheet 4, and Z2 the 10 V. U1 is a 7404. R1 and R2 are 470 ohm."


class PartsToldApart(unittest.TestCase):
    def test_a_part_only_one_builder_has_is_told_apart_and_is_no_difference(self):
        first = a_paper("+5: U1.14, Z101.1", "GND: U1.7, Z101.2")
        second = a_paper("+5: U1.14", "GND: U1.7")
        self.assertEqual(nets.differences(first, second), [])
        self.assertEqual(nets.told_apart(first, second), ({"Z101": {"Z101.1": "+5", "Z101.2": "GND"}}, {}))

    def test_a_z_number_that_stands_on_no_sheet_is_each_builders_own_and_the_two_are_never_matched(self):
        first = a_paper("+5: U1.14, Z101.1", "GND: U1.7, Z101.2")
        second = a_paper("+5: U1.14", "GND: U1.7", "MAINS: Z101.1, Z102.1")
        self.assertEqual(len(nets.differences(first, second)), 2)
        self.assertEqual(nets.differences(first, second, SHEETS), [])
        self.assertEqual(nets.told_apart(first, second, SHEETS),
                         ({"Z101": {"Z101.1": "+5", "Z101.2": "GND"}}, {"Z101": {"Z101.1": "MAINS"}, "Z102": {"Z102.1": "MAINS"}}))

    def test_a_z_number_the_sheets_give_is_the_sheets_part_and_is_matched(self):
        first = a_paper("+5: R1.1, Z1.k", "GND: R1.2, Z1.a")
        second = a_paper("+5: R1.1, Z1.a", "GND: R1.2, Z1.k")
        self.assertEqual(len(nets.differences(first, second, SHEETS)), 1)
        self.assertEqual(nets.told_apart(first, second, SHEETS), ({}, {}))

    def test_a_number_the_sheets_give_inside_a_longer_one_is_not_that_part(self):
        first = a_paper("+5: U1.14, Z10.1")
        second = a_paper("+5: U1.14", "MAINS: Z10.1, U1.7")
        self.assertEqual(nets.differences(first, a_paper("+5: U1.14"), SHEETS + " Z101 is a disc."), [])
        self.assertEqual(len(nets.differences(first, second, SHEETS + " Z101 is a disc.")), 1)


class WhatAPaperSaysOfItself(unittest.TestCase):
    def test_a_point_written_on_two_lines_joins_the_two_and_is_told(self):
        first = a_paper("N1: U1.1, U2.3", "N2: U2.3, U3.4")
        second = a_paper("N: U1.1, U2.3, U3.4")
        self.assertEqual(first.twice, {"U2.3"})
        self.assertEqual(nets.differences(first, second), [])

    def test_a_point_both_open_and_on_a_net_is_told(self):
        self.assertEqual(a_paper("N1: U1.1, U2.3", "OPEN: U2.3").twice, {"U2.3"})


if __name__ == "__main__":
    unittest.main()
