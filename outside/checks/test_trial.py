"""A trial at the bench: seat the PROMs, switch on, strike keys, read the page. Outside the seal.

The room tells Peter what the page shows and nothing else. So the room needs
her machine as she meets it: a page, and a keyboard that locks the keys her
case cannot print. The keyboard is figure 7 of the 1964 description.

The program tried here is the room's own. It is not Peter's and does not do
his job: it answers each key with the line held at space for five bits.
"""
import unittest

from harness import teleprinter, trial as bench
from harness.node import Stopped
from harness.trial import trial
from support.roomcode import BIT, proms, reads_as, space_for

A, B, P, Q, Z = 0x03, 0x19, 0x16, 0x17, 0x11
LETTER_SHIFT, FIGURE_SHIFT, CARRIAGE_RETURN, LINE_FEED = 0x1F, 0x1B, 0x08, 0x02

ANSWER = (
    "        FIM P0,$00\n        SRC P0\n"
    "IDLE:   JCN TZ,IDLE\n" + "        JMS BIT\n" * 12 + space_for(5) + "        JMS BIT\n" * 3 + "        JUN IDLE\n" + BIT
)


class ThePage(unittest.TestCase):
    def test_letters_are_printed_small(self):
        self.assertEqual(teleprinter.page([A, B]), ["ab"])

    def test_after_the_figure_shift_the_same_characters_print_as_figures(self):
        self.assertEqual(teleprinter.page([FIGURE_SHIFT, Q, P, Z, B]), ["10+?"])

    def test_a_letter_shift_brings_the_letters_back(self):
        self.assertEqual(teleprinter.page([FIGURE_SHIFT, Q, LETTER_SHIFT, Q]), ["1q"])

    def test_a_new_line_is_a_carriage_return_and_a_line_feed(self):
        self.assertEqual(teleprinter.page([A, CARRIAGE_RETURN, LINE_FEED, B]), ["a", "b"])

    def test_a_line_feed_alone_keeps_the_column(self):
        self.assertEqual(teleprinter.page([A, LINE_FEED, B]), ["a", " b"])

    def test_a_place_struck_twice_is_a_blot(self):
        self.assertEqual(teleprinter.page([A, B, CARRIAGE_RETURN, B]), ["#b"])

    def test_the_page_may_begin_in_figures(self):
        self.assertEqual(teleprinter.page([Q], case="figures"), ["1"])

    def test_a_figure_with_no_type_in_the_record_is_shown_as_unknown(self):
        self.assertEqual(teleprinter.page([FIGURE_SHIFT, 0x0D]), ["<figure of f>"])


class HerKeyboard(unittest.TestCase):
    def test_a_letter_key_sends_its_character(self):
        self.assertEqual(teleprinter.key("a", case="letters"), A)

    def test_a_figure_key_sends_the_character_of_the_letter_it_shares(self):
        self.assertEqual(teleprinter.key("1", case="figures"), Q)

    def test_plus_is_the_z_key_and_the_question_mark_is_the_b_key(self):
        self.assertEqual([teleprinter.key("+", case="figures"), teleprinter.key("?", case="figures")], [Z, B])

    def test_the_z_key_is_never_locked(self):
        self.assertEqual([teleprinter.key("z", case="figures"), teleprinter.key("+", case="letters")], [Z, Z])

    def test_a_figure_key_is_locked_in_letters(self):
        with self.assertRaises(teleprinter.Locked):
            teleprinter.key("1", case="letters")

    def test_a_key_that_carries_only_a_letter_is_locked_in_figures(self):
        with self.assertRaises(teleprinter.Locked):
            teleprinter.key("q", case="figures")

    def test_the_two_shift_keys_and_the_line_keys_are_named(self):
        self.assertEqual(
            [teleprinter.key(name, case="letters") for name in ("<1...>", "<A...>", "<cr>", "<lf>", " ")],
            [FIGURE_SHIFT, LETTER_SHIFT, CARRIAGE_RETURN, LINE_FEED, 0x04],
        )

REMEMBERS = (
    "        FIM P0,$00\n        SRC P0\n        RDM\n        JCN AN,FULL\n        LDM 1\n        WRM\n"
    + space_for(1) + "HALT:   JUN HALT\n"
    + "FULL:   NOP\n" + space_for(5) + "STOP:   JUN STOP\n" + BIT
)


class ATrial(unittest.TestCase):
    def test_it_gives_what_was_printed_before_the_first_key_and_after_each(self):
        seen = trial(proms(ANSWER), ["a", "<1...>", "1"])
        self.assertEqual(seen.printed, [[], [A, reads_as(5)], [FIGURE_SHIFT, reads_as(5)], [Q, reads_as(5)]])

    def test_her_keyboard_is_as_she_left_it_and_a_locked_key_is_refused(self):
        with self.assertRaises(teleprinter.Locked):
            trial(proms(ANSWER), ["1"])

    def test_a_shift_from_the_node_moves_her_printer_and_not_her_lock(self):
        # Siemens, December 1964, 5.11: the locking rail is moved by striking A... or 1... and by nothing else it names.
        # The room's program answers each key with one bit of space, which her printer reads as a letter shift.
        answers_a_letter_shift = (
            "        FIM P0,$00\n        SRC P0\n"
            "IDLE:   JCN TZ,IDLE\n" + "        JMS BIT\n" * 12 + space_for(1) + "        JMS BIT\n" * 9 + "        JUN IDLE\n" + BIT
        )
        seen = trial(proms(answers_a_letter_shift), ["<1...>", "1"])
        self.assertEqual(seen.printed[1], [FIGURE_SHIFT, LETTER_SHIFT])
        self.assertEqual(seen.printed[2][0], Q)
        self.assertEqual(seen.page(), ["q"])

    def test_her_own_shift_key_moves_her_lock_though_she_does_not_wait_for_the_printer(self):
        seen = trial(proms("HALT:   JUN HALT\n"), ["<1...>", "<and at once>", "1"])
        self.assertEqual(seen.printed[-1], [FIGURE_SHIFT, Q])

    def test_the_hand_switch_is_moved_like_a_key_is_struck(self):
        # The room's program waits for the loop to open, then to close, and then holds the line at space for five bits.
        program = (
            "        FIM P0,$00\n        SRC P0\nOPEN:   JCN TZ,OPEN\nSHUT:   JCN TN,SHUT\n"
            + "        JMS BIT\n" * 3 + space_for(5) + "HALT:   JUN HALT\n" + BIT
        )
        seen = trial(proms(program), ["<S2 to the line>", "<S2 to her machine>"])
        self.assertNotIn(reads_as(5), seen.printed[1])
        self.assertEqual(seen.printed[2][-1:], [reads_as(5)])

    def test_the_mains_are_taken_off_at_the_wall_and_put_on_like_a_key_is_struck(self):
        # The room's program looks at one RAM cell when it wakes. If the cell is empty it fills it and holds the line
        # at space for one bit. If the cell is full it holds the line at space for five.
        seen = trial(proms(REMEMBERS), ["<mains off at the wall>", "<mains on at the wall>"])
        self.assertEqual(seen.printed, [[reads_as(1)], [], [reads_as(1)]])

    def test_a_node_switched_on_twice_without_the_mains_off_is_not_how_the_cell_is_emptied(self):
        # The same program with a key between: the key does not wake it again, so the cell is asked once.
        seen = trial(proms(REMEMBERS), ["a"])
        self.assertEqual(seen.printed[0], [reads_as(1)])
        self.assertNotIn(reads_as(1), seen.printed[1])

    def test_no_key_is_struck_while_the_mains_are_off(self):
        with self.assertRaises(bench.MainsOff):
            trial(proms(REMEMBERS), ["<mains off at the wall>", "a"])

    def test_a_look_at_a_pin_does_not_outlast_the_mains(self):
        with self.assertRaises(bench.MainsOff):
            trial(proms(REMEMBERS), ["<mains off at the wall>", "<mains on at the wall>"], pin="TEST")

    def test_two_keys_may_be_struck_with_no_wait_between_them(self):
        seen = trial(proms(ANSWER), ["a", "<and at once>", "b"])
        self.assertEqual(seen.printed[1:3], [[], []])
        self.assertEqual(seen.printed[3][0], A)

    def test_the_page_is_all_of_it_in_order(self):
        seen = trial(proms(ANSWER), ["a"])
        self.assertEqual(seen.page(), teleprinter.page([A, reads_as(5)]))


class WhatTheRoomTellsOfATrial(unittest.TestCase):
    """Only what her page shows, and what her keyboard lets her feel. No shift is named."""

    def test_a_shift_from_the_node_is_not_named_and_the_lock_is(self):
        seen = bench.Seen([[CARRIAGE_RETURN, LINE_FEED, FIGURE_SHIFT, Z, B, LETTER_SHIFT], [FIGURE_SHIFT], [Q]], "letters")
        self.assertEqual(seen.told(["<1...>", "1"]), [
            "switched on",
            "   |",
            "   |+?",
            "   the figure keys are locked",
            "she strikes <1...>",
            "   nothing on the page",
            "   the keys that carry only a letter are locked",
            "she strikes 1",
            "   |+?1",
        ])

    def test_a_shift_from_the_node_is_not_told_as_a_lock(self):
        seen = bench.Seen([[], [FIGURE_SHIFT], [Q, LETTER_SHIFT], [Q]], "letters")
        self.assertEqual(seen.told(["<1...>", "1", "1"]), [
            "switched on",
            "   nothing on the page",
            "   the figure keys are locked",
            "she strikes <1...>",
            "   nothing on the page",
            "   the keys that carry only a letter are locked",
            "she strikes 1",
            "   |1",
            "she strikes 1",
            "   |1q",
        ])

    def test_a_key_struck_with_no_wait_is_told_with_the_next(self):
        seen = bench.Seen([[], [], [], [A, B]], "letters")
        self.assertEqual(seen.told(["a", "<and at once>", "b"]), [
            "switched on",
            "   nothing on the page",
            "   the figure keys are locked",
            "she strikes a, and at once",
            "she strikes b",
            "   |ab",
        ])

    def test_the_mains_are_told_as_taken_off_and_put_on(self):
        seen = bench.Seen([[], [], [A]], "letters")
        self.assertEqual(seen.told(["<mains off at the wall>", "<mains on at the wall>"])[3:], [
            "the mains are taken off at the wall",
            "   her machine runs on: the loop has no current, and every turn takes the sign that has no character",
            "   nothing on the page",
            "the mains are put on at the wall",
            "   |a",
        ])

    def test_her_machine_is_told_as_running_on_and_printing_nothing_while_the_loop_is_dead(self):
        # Siemens' description of December 1964: no current starts the receiver's shaft, and only the
        # current of the stop step holds it again. Sign 32, five no-currents, has no character in either case.
        seen = trial(proms(REMEMBERS), ["<mains off at the wall>", "<mains on at the wall>"])
        told = seen.told(["<mains off at the wall>", "<mains on at the wall>"])
        off = told.index("the mains are taken off at the wall")
        self.assertEqual(told[off + 1:off + 3], [
            "   her machine runs on: the loop has no current, and every turn takes the sign that has no character",
            "   nothing on the page",
        ])
        self.assertNotIn("her machine runs on", " ".join(told[off + 3:]))

    def test_the_hand_switch_is_told_as_a_move(self):
        seen = bench.Seen([[], [0x00], []], "letters")
        self.assertEqual(seen.told(["<S2 to the line>", "<S2 to her machine>"])[3:], [
            "she moves S2 to the line terminals",
            "   nothing on the page",
            "she moves S2 to her machine",
            "   nothing on the page",
        ])


class ATrialThatOutlastsTheEmulator(unittest.TestCase):
    """The emulator gives up after ten minutes on the line. That is not a quiet printer, and must not read as one."""

    class _ANodeThatHasStopped:
        class teleprinter:
            @staticmethod
            def read(patience):
                raise Stopped("nothing more was printed before the emulator stopped")

    def test_it_is_not_taken_for_a_quiet_printer(self):
        with self.assertRaises(Stopped):
            bench._until_quiet(self._ANodeThatHasStopped, quiet=0.01)

    def test_a_trial_says_how_long_the_emulator_may_run(self):
        with self.assertRaises(Stopped):
            trial(proms(ANSWER), [], line_seconds=1, quiet=5)

    def test_left_alone_a_trial_may_run_an_hour_on_the_line(self):
        self.assertEqual(bench.LINE_SECONDS, 3600)


if __name__ == "__main__":
    unittest.main()
