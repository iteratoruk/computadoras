"""The room's node, built from Peter's sheets. Outside the seal: this check is from the future.

The clock is 625 kHz. There are four PROM sockets, and an empty one reads as
00. Her keyboard, her printer and the node are in one loop: she sees what she
types, and the node hears its own sending. Two RAM chips sit on each of two
lines, and a chip's number comes from its kind.

Every program run here is the room's own. None is Peter's and none does his
job. No listing of his runs anywhere until he has built his node and burned
the PROM.
"""
import unittest

from harness.node import Node, Silence
from support.roomcode import BIT, proms, reads_as, space_for

HALT = "HALT:   JUN HALT\n"
A_KEY = 0b00100


def line_on(chip):
    """Choose the RAM chip whose port keys the loop."""
    return f"        FIM P0,${chip << 6:02X}\n        SRC P0\n"


class TheClock(unittest.TestCase):
    PROGRAM = line_on(0) + space_for(5) + HALT + BIT

    def test_five_bits_by_the_programs_count_are_five_bits_on_the_line(self):
        with Node("banco", proms(self.PROGRAM)) as node:
            self.assertEqual(node.teleprinter.read(), reads_as(5))

    def test_the_rehearsals_node_runs_the_same_count_faster(self):
        with Node("nodo", proms(self.PROGRAM)) as node:
            self.assertEqual(node.teleprinter.read(), reads_as(4))


class TheSockets(unittest.TestCase):
    def test_the_processor_walks_through_empty_sockets_and_loses_nothing(self):
        # First pass: R7 is 0. Mark it, signal, and jump into the empty second socket.
        # The walk goes on through the third and fourth, past the last socket, and round to 000.
        program = line_on(0) + """
        LD R7
        JCN AN,AGAIN
        INC R7
""" + space_for(5) + """
        JUN $100
AGAIN:
""" + space_for(3) + HALT + BIT
        sockets = proms(program)
        self.assertEqual([socket is not None for socket in sockets], [True, False, False, False])
        with Node("banco", sockets) as node:
            self.assertEqual([node.teleprinter.read(), node.teleprinter.read()], [reads_as(5), reads_as(3)])


class TheLoop(unittest.TestCase):
    def test_with_no_prom_at_all_her_printer_still_prints_what_she_types(self):
        with Node("banco", [None, None, None, None]) as node:
            self.assertEqual(node.teleprinter.type_and_read(A_KEY), A_KEY)

    def test_the_node_hears_its_own_sending(self):
        program = line_on(0) + """
        LDM 1
        WMP
        JCN TN,HEARD
""" + space_for(2) + HALT + "HEARD:\n" + space_for(5) + HALT + BIT
        with Node("banco", proms(program)) as node:
            self.assertEqual(node.teleprinter.read(), reads_as(5))

    def test_the_node_hears_her_and_she_sees_her_own_key(self):
        program = line_on(0) + "IDLE:   JCN TZ,IDLE\n" + "        JMS BIT\n" * 12 + space_for(5) + HALT + BIT
        with Node("banco", proms(program)) as node:
            self.assertEqual(node.teleprinter.type_and_read(A_KEY), A_KEY)
            self.assertEqual(node.teleprinter.read(), reads_as(5))


class TheRamChips(unittest.TestCase):
    """Sheet 5: two chips on each of two lines. A 4002-1 is chip 0 or 1, a 4002-2 is chip 2 or 3."""

    def program(self, first, second, absent):
        """Write a different value to each of the four chips, read all four back, and read a chip that is not there."""
        text = line_on(first)
        chips = [(0, first, 1), (0, second, 2), (1, first, 3), (1, second, 4)]
        for line, chip, value in chips:
            text += f"        LDM {line}\n        DCL\n        FIM P1,${chip << 6:02X}\n        SRC P1\n        LDM {value}\n        WRM\n"
        for line, chip, value in chips + [(0, absent, 15)]:
            text += (f"        LDM {line}\n        DCL\n        FIM P1,${chip << 6:02X}\n        SRC P1\n        RDM\n        XCH R4\n"
                     f"        LDM {value}\n        CLC\n        SUB R4\n        JCN AN,WRONG\n")
        text += "        LDM 0\n        DCL\n        SRC P0\n" + space_for(5) + HALT
        text += "WRONG:  LDM 0\n        DCL\n        SRC P0\n" + space_for(2) + HALT + BIT
        return text

    def test_four_chips_of_the_first_kind_are_chips_0_and_1_on_each_line(self):
        with Node("banco", proms(self.program(0, 1, absent=2)), seats=["4002-1"] * 4) as node:
            self.assertEqual(node.teleprinter.read(), reads_as(5))

    def test_four_chips_of_the_second_kind_are_chips_2_and_3_on_each_line(self):
        with Node("banco", proms(self.program(2, 3, absent=0)), seats=["4002-2"] * 4) as node:
            self.assertEqual(node.teleprinter.read(), reads_as(5))

    def test_a_program_written_for_the_first_kind_finds_no_line_on_the_second(self):
        with Node("banco", proms(TheClock.PROGRAM), seats=["4002-2"] * 4) as node:
            with self.assertRaises(Silence):
                node.teleprinter.read(patience=3)


if __name__ == "__main__":
    unittest.main()
