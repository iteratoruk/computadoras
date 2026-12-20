"""What the processor reads from a PROM cell nobody programmed. Outside the seal.

The parts catalogue records, for each PROM, the level an erased cell leaves at
its pins, and for each way of putting a PROM on the bus, what the processor
makes of a high level. The harness fills unprogrammed cells from that record.
"""
import unittest

from harness.prom import burn

LISTING = "outside/checks/support/short.lst"
FIRST_CELL_NOT_PROGRAMMED = 0x002
THE_FIRST_WEEK = 1
A_WEEK_IN_PHASE_2 = 60


class AnErasedCell(unittest.TestCase):
    def read(self, prom, behind):
        return burn(LISTING, prom=prom, behind=behind, week=A_WEEK_IN_PHASE_2)[0][FIRST_CELL_NOT_PROGRAMMED]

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
            burn(LISTING, prom="1702", behind="ttl", week=A_WEEK_IN_PHASE_2)[0][:FIRST_CELL_NOT_PROGRAMMED],
            burn(LISTING, prom="1702A", behind="4008-4009", week=A_WEEK_IN_PHASE_2)[0][:FIRST_CELL_NOT_PROGRAMMED],
        )

    def test_a_prom_that_is_not_in_the_catalogue_is_refused(self):
        with self.assertRaises(LookupError):
            burn(LISTING, prom="2708", behind="ttl", week=A_WEEK_IN_PHASE_2)


class APartBeforeItsFirstWeekOnSale(unittest.TestCase):
    """A later document may speak for a part already on sale. It may not bring one forward."""

    def test_a_1702_behind_ttl_is_on_sale_in_the_first_week(self):
        self.assertEqual(
            burn(LISTING, prom="1702", behind="ttl", week=THE_FIRST_WEEK)[0][FIRST_CELL_NOT_PROGRAMMED], 0x00
        )

    def test_a_1702a_is_refused_in_the_first_week(self):
        with self.assertRaises(LookupError):
            burn(LISTING, prom="1702A", behind="ttl", week=THE_FIRST_WEEK)

    def test_the_4008_and_4009_are_refused_in_the_first_week(self):
        with self.assertRaises(LookupError):
            burn(LISTING, prom="1702", behind="4008-4009", week=THE_FIRST_WEEK)

    def test_every_entry_in_the_record_has_a_first_week(self):
        import tomllib
        with open("outside/catalogue/proms.toml", "rb") as record:
            catalogue = tomllib.load(record)
        for kind in catalogue:
            for name, entry in catalogue[kind].items():
                self.assertIsInstance(entry.get("first_week"), int, f"{kind} {name}")


if __name__ == "__main__":
    unittest.main()
