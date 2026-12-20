"""Spike 0, the loop on a factory node. Outside the seal: this check is from the future.

A teleprinter is on the node's one port. She types a five-bit character.
The node must take it in, hold it in RAM, and print the same character back.
The characters are raw five-bit values. No telegraph code is assumed.
"""
import unittest

from harness.node import Node
from harness.prom import burn

LISTING = "inside/node/eco.lst"

# One bit alone at each end, both alternations, all marks, all spaces.
TYPED = [0b00001, 0b10000, 0b10101, 0b01010, 0b11111, 0b00000]


class TheLoop(unittest.TestCase):
    def test_what_she_types_is_printed_back(self):
        with Node(proms=burn(LISTING, prom="1702", behind="ttl", week=1)) as node:
            printed = [node.teleprinter.type_and_read(character) for character in TYPED]
        self.assertEqual(printed, TYPED)

    def test_the_test_program_fits_in_one_prom(self):
        proms = burn(LISTING, prom="1702", behind="ttl", week=1)
        self.assertEqual(len(proms), 1)
        self.assertEqual(len(proms[0]), 256)


if __name__ == "__main__":
    unittest.main()
