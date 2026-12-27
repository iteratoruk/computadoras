"""The sector machine's stand-in. Outside the seal: this check is from the future.

Open SIMH's PDP-8, fetched at the pin and never edited. It is a PDP-8/E, a
parallel machine, standing for a serial one.

A run must replay exactly. So no key comes from the host: each is put into the
keyboard's buffer while the machine is stopped at a count of instructions. And
no program may ask the simulator's clock, which is set from the host's.

Every program run here is the room's own.
"""
import unittest
from concurrent.futures import ThreadPoolExecutor

from harness import sector

# Wait for a key, read it, print it, wait for the printer, and again. Loaded at 200.
#   200 KSF   201 JMP 200   202 KRB   203 TLS   204 TSF   205 JMP 204   206 JMP 200
ECHO = [0o6031, 0o5200, 0o6036, 0o6046, 0o6041, 0o5204, 0o5200]
# Ask the clock whether it has ticked, for ever.
#   200 CLSK  201 JMP 200   202 JMP 200
ASKS_THE_CLOCK = [0o6133, 0o5200, 0o5200]


class ARunReplays(unittest.TestCase):
    def test_the_same_keys_give_the_same_run_to_the_instruction(self):
        once = sector.run(ECHO, keys=b"HOLA")
        again = sector.run(ECHO, keys=b"HOLA")
        self.assertEqual(once.printed, b"HOLA")
        self.assertEqual(once, again)

    def test_a_key_arrives_at_a_count_of_instructions(self):
        seen = sector.run(ECHO, keys=b"HOLA", instructions_between_keys=20000)
        self.assertEqual(seen.at_each_key, (20000, 40000, 60000, 80000))
        self.assertEqual(seen.instructions, 100000)

    def test_eight_at_once_give_the_run_that_one_alone_gives(self):
        alone = sector.run(ECHO, keys=b"SECTOR 1")
        with ThreadPoolExecutor(max_workers=8) as together:
            runs = list(together.map(lambda _: sector.run(ECHO, keys=b"SECTOR 1"), range(8)))
        self.assertEqual(runs, [alone] * 8)

    def test_a_run_holds_the_whole_of_core_and_the_registers(self):
        seen = sector.run(ECHO, keys=b"A")
        self.assertEqual(len(seen.core), 4096)
        self.assertEqual(seen.core[0o200:0o207], tuple(ECHO))
        self.assertEqual(sum(seen.core), sum(ECHO))
        self.assertIn(seen.pc, (0o200, 0o201))

    def test_a_program_that_asks_the_clock_is_refused(self):
        with self.assertRaises(sector.Refused) as refusal:
            sector.run(ASKS_THE_CLOCK, keys=b"")
        self.assertEqual(refusal.exception.word, 0o6133)
        self.assertEqual(refusal.exception.at, 0o200)


HERE = 0o5201  # JMP 201: stay here


class WhatAnEightSDidNotHave(unittest.TestCase):
    """The stand-in is an 8/E. The record says what of it an 8/S had not, from the maker's books."""

    def refusal_of(self, word):
        with self.assertRaises(sector.Refused, msg=f"{word:04o} was obeyed") as refusal:
            sector.run([word, HERE])
        self.assertEqual((refusal.exception.word, refusal.exception.at), (word, 0o200))
        return str(refusal.exception)

    def test_the_byte_swap_is_refused(self):
        for word in (0o7002, 0o7102, 0o7202):
            self.assertIn("BSW", self.refusal_of(word))

    def test_an_increment_with_a_rotate_is_refused(self):
        for word in (0o7005, 0o7011, 0o7007, 0o7013, 0o7205):
            self.assertIn("may not be combined", self.refusal_of(word))

    def test_the_mq_register_is_refused(self):
        for word in (0o7401, 0o7421, 0o7501, 0o7521, 0o7621):
            self.assertIn("two groups", self.refusal_of(word))

    def test_the_six_added_processor_instructions_are_refused(self):
        for word in (0o6000, 0o6003, 0o6004, 0o6005, 0o6006, 0o6007):
            self.assertIn("ION, 6001, and IOF, 6002", self.refusal_of(word))

    def test_the_teleprinters_four_added_instructions_are_refused(self):
        for word in (0o6030, 0o6035, 0o6040, 0o6045):
            self.refusal_of(word)

    def test_every_refusal_names_the_makers_book_and_its_shelf(self):
        for word, why in sector.refused_words().items():
            self.assertRegex(why, r"host's time|Library\. PDP-8/S Users Handbook", msg=f"{word:04o}")

    def test_what_an_eight_s_had_is_obeyed(self):
        # CLA IAC; RAL; CIA; RTR; ION; IOF; SMP, which this machine has no parity to skip on; and stay.
        program = [0o7201, 0o7004, 0o7041, 0o7012, 0o6001, 0o6002, 0o6101, 0o5207]
        seen = sector.run(program, instructions_between_keys=100)
        self.assertEqual((seen.pc, seen.ac, seen.link), (0o207, 0o1777, 1))


if __name__ == "__main__":
    unittest.main()
