"""What the processor reads from a PROM cell nobody programmed. Outside the seal.

The parts catalogue records, for each PROM, the level an erased cell leaves at
its pins, and for each way of putting a PROM on the bus, what the processor
makes of a high level. The harness fills unprogrammed cells from that record.
"""
import unittest

from harness.prom import burn

LISTING = "inside/node/eco.lst"
FIRST_CELL_NOT_PROGRAMMED = 0x039


class AnErasedCell(unittest.TestCase):
    def read(self, prom, behind):
        return burn(LISTING, prom=prom, behind=behind)[0][FIRST_CELL_NOT_PROGRAMMED]

    def test_a_1702_behind_ttl_reads_as_no_operation(self):
        self.assertEqual(self.read("1702", "ttl"), 0x00)

    def test_a_1702_behind_the_4008_and_4009_reads_as_all_ones(self):
        self.assertEqual(self.read("1702", "4008-4009"), 0xFF)

    def test_a_1702a_behind_the_4008_and_4009_reads_as_no_operation(self):
        self.assertEqual(self.read("1702A", "4008-4009"), 0x00)

    def test_a_1702a_behind_ttl_reads_as_all_ones(self):
        self.assertEqual(self.read("1702A", "ttl"), 0xFF)

    def test_the_program_itself_is_the_same_whatever_the_part(self):
        self.assertEqual(
            burn(LISTING, prom="1702", behind="ttl")[0][:FIRST_CELL_NOT_PROGRAMMED],
            burn(LISTING, prom="1702A", behind="4008-4009")[0][:FIRST_CELL_NOT_PROGRAMMED],
        )

    def test_a_prom_that_is_not_in_the_catalogue_is_refused(self):
        with self.assertRaises(LookupError):
            burn(LISTING, prom="2708", behind="ttl")


if __name__ == "__main__":
    unittest.main()
