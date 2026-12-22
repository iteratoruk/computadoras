"""A look at one pin in a trial. Outside the seal: this check is from the future.

The room's node has no volts. A look shows when a point changed and to what
level, for the few points the wiring holds:

    TEST          pin 10 of the 4004. 1 while the loop is at space.
    the loop      at the terminals. 1 while current flows: mark.
    U17 O0        the node's key. 1 opens it.
    U17 O1 to O3  the other three pins of that port, which go to posts.

One pin is looked at in one trial. A trial with no pin named looks at none.
Every program here is the room's own.
"""
import unittest

from harness import trial as bench
from support.roomcode import BIT, proms, space_for

HALT = "HALT:   JUN HALT\n"
LINE = "        FIM P0,$00\n        SRC P0\n"
# The room's BIT is 1,555 machine cycles of 12.8 microseconds, and the key takes a few more to move.
FIVE_BITS = 5 * 1555 * 12.8e-6
A_FEW_CYCLES = 20 * 12.8e-6


def last_pulse(changes):
    """The last two changes at a pin: the levels, and the seconds between them."""
    (began, first), (ended, second) = changes[-2:]
    return (first, second), ended - began


class APinLookedAt(unittest.TestCase):
    def test_test_at_the_4004_is_1_for_as_long_as_the_node_holds_the_loop_at_space(self):
        seen = bench.trial(proms(LINE + space_for(5) + HALT + BIT), [], pin="TEST")
        levels, held = last_pulse(seen.pin)
        self.assertEqual(levels, (1, 0))
        self.assertAlmostEqual(held, FIVE_BITS, delta=A_FEW_CYCLES)

    def test_the_loop_is_0_for_the_same_time(self):
        seen = bench.trial(proms(LINE + space_for(5) + HALT + BIT), [], pin="the loop")
        levels, held = last_pulse(seen.pin)
        self.assertEqual(levels, (0, 1))
        self.assertAlmostEqual(held, FIVE_BITS, delta=A_FEW_CYCLES)

    def test_the_key_is_1_while_the_node_opens_it_and_her_typing_does_not_show_there(self):
        seen = bench.trial(proms(LINE + space_for(5) + HALT + BIT), ["a", "b"], pin="U17 O0")
        self.assertEqual([level for _, level in seen.pin], [0, 1, 0])

    def test_her_typing_shows_at_test(self):
        seen = bench.trial(proms(HALT), ["e"], pin="TEST")
        # e is bit 1 alone: the start and bits 2 to 5 are space, so TEST is 1, 0, 1 and 0 again.
        self.assertEqual([level for _, level in seen.pin][-4:], [1, 0, 1, 0])

    def test_a_post_of_the_port_shows_what_the_program_wrote_and_the_loop_does_not_move(self):
        program = LINE + "        LDM 4\n        WMP\n" + HALT
        self.assertEqual(bench.trial(proms(program), [], pin="U17 O2").pin[-1][1], 1)
        self.assertEqual(bench.trial(proms(program), [], pin="U17 O0").pin[-1][1], 0)

    def test_a_pin_the_room_does_not_model_is_refused_before_anything_runs(self):
        with self.assertRaises(LookupError) as refused:
            bench.trial(proms(HALT), [], pin="SYNC")
        self.assertIn("TEST", str(refused.exception))

    def test_a_trial_with_no_pin_named_looks_at_none(self):
        self.assertIsNone(bench.trial(proms(HALT), []).pin)


class WhatTheRoomTellsOfALook(unittest.TestCase):
    """Each level and how long it held. A hold of a second or more is the room waiting between keys, and is not timed."""

    def test_it_tells_each_level_and_how_long_it_held(self):
        seen = bench.Seen([[]], "letters", pin=[(0.0, 1), (0.25, 0), (30.0, 1), (30.02, 0), (30.1201, 1)])
        self.assertEqual(seen.looked(), [
            "   1 for    250.0 ms",
            "   0 for a second or more",
            "   1 for     20.0 ms",
            "   0 for    100.1 ms",
            "   1 to the end",
        ])

    def test_a_pin_that_never_moved_is_told_so(self):
        self.assertEqual(bench.Seen([[]], "letters", pin=[(0.0, 0)]).looked(), ["   0 to the end"])


if __name__ == "__main__":
    unittest.main()
