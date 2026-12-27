"""The second emulator against the first. Outside the seal: this check is from the future.

The first is the pinned MAME core in the room's wiring. The second is
inside4004 by Patrick LeBoutillier, a model of the chips themselves, fetched
at setup and never vendored. The room wires the same loop round it: her
keyboard, her printer, the node's key and the hand switch.

The same PROMs are run on both, the same keys are struck, and the room reads
what her printer printed. Every program run here is the room's own.
"""
import unittest

from harness import second, trial as first
from support.roomcode import BIT, proms, reads_as, space_for

HALT = "HALT:   JUN HALT\n"
LINE = "        FIM P0,$00\n        SRC P0\n"
A, FIGURE_SHIFT, Q = 0x03, 0x1B, 0x17
# These programs answer within a few bits, so the room need not wait long for a quiet printer.
QUIET = 30


class TheSecondEmulator(unittest.TestCase):
    def test_five_bits_by_the_programs_count_are_five_bits_on_its_line(self):
        seen = second.trial(proms(LINE + space_for(5) + HALT + BIT), [], quiet_bits=QUIET)
        self.assertEqual(seen.printed, [[reads_as(5)]])

    def test_it_answers_her_keys_as_the_first_does(self):
        answer = (
            LINE + "IDLE:   JCN TZ,IDLE\n" + "        JMS BIT\n" * 12 + space_for(5)
            + "        JMS BIT\n" * 3 + "        JUN IDLE\n" + BIT
        )
        keys = ["a", "<1...>", "1"]
        on_the_second = second.trial(proms(answer), keys, quiet_bits=QUIET).printed
        self.assertEqual(on_the_second, first.trial(proms(answer), keys).printed)
        self.assertEqual(on_the_second[1:], [[A, reads_as(5)], [FIGURE_SHIFT, reads_as(5)], [Q, reads_as(5)]])

    def test_its_hand_switch_opens_the_loop_and_closes_it(self):
        program = LINE + "OPEN:   JCN TZ,OPEN\nSHUT:   JCN TN,SHUT\n" + "        JMS BIT\n" * 3 + space_for(5) + HALT + BIT
        seen = second.trial(proms(program), ["<S2 to the line>", "<S2 to her machine>"], quiet_bits=QUIET)
        self.assertNotIn(reads_as(5), seen.printed[1])
        self.assertEqual(seen.printed[2][-1:], [reads_as(5)])

    def test_its_ram_keeps_nothing_with_the_mains_off_as_the_firsts_does_not(self):
        # If a RAM cell is empty when the node wakes, fill it and hold the line at space for one bit. If full, for five.
        program = (
            LINE + "        RDM\n        JCN AN,FULL\n        LDM 1\n        WRM\n" + space_for(1) + HALT
            + "FULL:   NOP\n" + space_for(5) + "STOP:   JUN STOP\n" + BIT
        )
        keys = ["<mains off at the wall>", "<mains on at the wall>"]
        seen = second.trial(proms(program), keys, quiet_bits=QUIET)
        self.assertEqual(seen.printed, [[reads_as(1)], [], [reads_as(1)]])
        self.assertEqual(seen.printed, first.trial(proms(program), keys).printed)

    def test_it_keeps_a_character_in_ram_and_gives_it_back(self):
        # Write 5 to chip 0, register 2, character 9. Read it back. Five bits if it is the same, two if not.
        program = LINE + """
        FIM P1,$29
        SRC P1
        LDM 5
        WRM
        FIM P1,$10
        SRC P1
        FIM P1,$29
        SRC P1
        RDM
        XCH R4
        LDM 5
        CLC
        SUB R4
        JCN AN,WRONG
""" + "        SRC P0\n" + space_for(5) + HALT + "WRONG:  SRC P0\n" + space_for(2) + HALT + BIT
        self.assertEqual(second.trial(proms(program), [], quiet_bits=QUIET).printed, [[reads_as(5)]])


if __name__ == "__main__":
    unittest.main()
