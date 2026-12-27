"""The sector machine's stand-in. Outside the seal: this check is from the future.

Open SIMH's PDP-8, fetched at the pin and never edited. It is a PDP-8/E, a
parallel machine, standing for a serial one.

A run must replay exactly. So no key comes from the host: each is put into the
keyboard's buffer while the machine is stopped at a count of instructions. And
no program may ask the simulator's clock, which is set from the host's.

Every program run here is the room's own, but one. FOCAL is the maker's, from
the maker's tape, which the build fetches by its hash and which is never committed.

The stand-in has no times. A run is priced by counting every word it executes
and charging each at the maker's time for a PDP-8/S.
"""
import os
import unittest
from dataclasses import replace
from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor
from unittest import mock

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

    def test_at_6101_the_stand_in_does_not_skip_where_an_eight_s_with_no_parity_error_does(self):
        # A difference the room records and does not lean on. Users Handbook F-85/S, page 29: SMP skips when the
        # memory parity error flag is 0. The stand-in has no such flag: to it 6101 is another device's instruction, and
        # it goes on to the next word. So SMP, then a jump an 8/S would skip, is taken here. CLA; SMP; JMP 204; IAC; stay.
        seen = sector.run([0o7200, 0o6101, 0o5204, 0o7001, 0o5204], instructions_between_keys=100)
        self.assertEqual((seen.pc, seen.ac), (0o204, 0))

    def test_at_6104_the_stand_in_goes_on_and_changes_nothing(self):
        # CMP clears the parity error flag on an 8/S. Here there is none to clear. CLA IAC; CMP; stay.
        seen = sector.run([0o7201, 0o6104, 0o5202], instructions_between_keys=100)
        self.assertEqual((seen.pc, seen.ac, seen.link), (0o202, 1, 0))


# The lookup's session: a sum, a stored line with a loop of three, its run, and a sine.
SESSION = ["TYPE 2+2", "1.1 FOR I=1,3;TYPE I,!", "GO", "TYPE FSIN(1)"]


class FocalRuns(unittest.TestCase):
    """FOCAL, 1969, from the maker's tape. The build fetches it by its hash. It is not the room's and is never committed."""

    def test_focal_answers_two_and_two_with_four(self):
        seen = sector.focal(["TYPE 2+2"])
        self.assertIn(b"TYPE 2+2", seen.printed)
        self.assertIn(b"4.0000", seen.printed)
        self.assertTrue(seen.printed.endswith(b"*"), msg=seen.printed)

    def test_the_same_session_gives_the_same_run_to_the_instruction(self):
        once = sector.focal(SESSION)
        again = sector.focal(SESSION)
        self.assertEqual(len(once.at_each_key), sum(len(line) + 1 for line in SESSION))
        self.assertEqual(once, again)

    def test_the_session_comes_to_no_refused_word(self):
        try:
            seen = sector.focal(SESSION)
        except sector.Refused as refusal:
            self.fail(f"FOCAL came to a word an 8/S did not have. {refusal}")
        for answer in (b"4.0000", b"1.0000", b"2.0000", b"3.0000", b"0.8415"):
            self.assertIn(answer, seen.printed)

    def test_a_session_that_never_comes_to_the_prompt_is_stopped(self):
        with self.assertRaisesRegex(RuntimeError, "too long"):
            sector.focal(["TYPE 2+2"], gives_up_after_instructions=100000)

    def test_without_the_tape_the_check_fails_and_says_how_to_fetch_it(self):
        with mock.patch.object(sector, "FOCAL", os.path.join(os.path.dirname(sector.FOCAL), "not-fetched.bin")):
            with self.assertRaisesRegex(FileNotFoundError, "run outside/emulators/build"):
                sector.focal(["TYPE 2+2"])


# Eight words, one of each kind the maker gives a time for, round and round. Loaded at 200.
#   200 CLA CLL    201 TAD 220    202 TAD I 221   203 DCA I 10
#   204 ISZ 222    205 SNA        206 TSF         207 JMP 200
# It skips nowhere: the accumulator is 0 at SNA and the printer's flag is down at TSF.
# Location 10 starts at 0, so the five rounds leave 0 in locations 1 to 5.
ONE_OF_EACH = [0o7300, 0o1220, 0o1621, 0o3410, 0o2222, 0o7450, 0o6041, 0o5200]
# By the handbook, in microseconds: 28, 36, 54, 82 through the auto-index, 54, 38, 38 and 28.
A_ROUND = 28 + 36 + 54 + 82 + 54 + 38 + 38 + 28
# Put JMP I 0 at location 1, switch interrupts on, and stay. A key then interrupts once.
#   200 TAD 204    201 DCA 1    202 ION    203 JMP 203    204 the word JMP I 0
INTERRUPTED_ONCE = [0o1204, 0o3001, 0o6001, 0o5203, 0o5400]
# TAD I 210, written as this page's location 10, then stay. Not an auto-index here. It would be one in page 0.
#   200 TAD I 210    201 JMP 201
THIS_PAGES_TEN = [0o1610, 0o5201]


def uncounted(seen):
    return replace(seen, tally=None, fetched_from_one=None)


class WhatARunCostsOnTheSerialMachine(unittest.TestCase):
    """The stand-in has no times. Each word executed is counted, and charged at the maker's time for an 8/S."""

    def test_a_round_of_one_of_each_is_priced_as_the_handbook_prices_it(self):
        seen = sector.run(ONE_OF_EACH, instructions_between_keys=40, counted=True)
        self.assertEqual({word: seen.tally[word] for word in ONE_OF_EACH}, dict.fromkeys(ONE_OF_EACH, 5))
        price = sector.price(seen)
        self.assertEqual(A_ROUND, 358)
        self.assertEqual(price.microseconds, 5 * 358)
        self.assertEqual(price.seconds, Decimal("0.00179"))
        self.assertEqual((price.interrupts, price.not_told), (0, 0))

    def test_the_tally_sums_to_the_simulators_own_count(self):
        seen = sector.run(ECHO, keys=b"HOLA", counted=True)
        self.assertEqual(len(seen.tally), 4096)
        self.assertEqual(sum(seen.tally), seen.instructions)
        self.assertEqual(sum(seen.tally), 100000)

    def test_a_counted_run_prints_and_ends_as_the_same_run_uncounted(self):
        plain = sector.run(ECHO, keys=b"HOLA")
        counted = sector.run(ECHO, keys=b"HOLA", counted=True)
        self.assertIsNone(plain.tally)
        self.assertEqual(uncounted(counted), plain)

    def test_a_refused_word_is_still_refused_in_a_counted_run(self):
        for word in (0o7002, 0o6133, 0o7421):
            with self.assertRaises(sector.Refused, msg=f"{word:04o} was obeyed") as refusal:
                sector.run([word, HERE], counted=True)
            self.assertEqual((refusal.exception.word, refusal.exception.at), (word, 0o200))

    def test_an_interrupt_is_charged_by_the_maintenance_manual(self):
        seen = sector.run(INTERRUPTED_ONCE, keys=b"A", instructions_between_keys=10, counted=True)
        self.assertEqual(seen.instructions, 20)
        self.assertEqual((seen.tally[0o1204], seen.tally[0o3001], seen.tally[0o6001]), (1, 1, 1))
        self.assertEqual((seen.tally[0o5203], seen.tally[0o5400]), (16, 1))
        price = sector.price(seen)
        self.assertEqual(price.interrupts, 1)
        self.assertEqual(price.microseconds, 36 + 46 + 38 + 16 * 28 + 46 + Decimal("32.2"))

    def test_going_to_location_1_with_interrupts_off_is_charged_no_interrupt(self):
        # JMP 1, and then the 177 words of AND 0 that an empty page 0 is, and JMP 1 again.
        seen = sector.run([0o5001], instructions_between_keys=128, counted=True)
        self.assertEqual(seen.fetched_from_one, 1)
        price = sector.price(seen)
        self.assertEqual(price.interrupts, 0)
        self.assertEqual(price.microseconds, 28 + 127 * 36)

    def test_this_pages_ten_is_charged_as_indirect_and_counted_as_not_told(self):
        price = sector.price(sector.run(THIS_PAGES_TEN, instructions_between_keys=10, counted=True))
        self.assertEqual(price.not_told, 1)
        self.assertEqual(price.microseconds, 54 + 9 * 28)

    def test_every_word_the_machine_obeys_has_a_time(self):
        refused = sector.refused_words()
        seen = sector.run([HERE], instructions_between_keys=1, counted=True)
        once_each = tuple(0 if word in refused else 1 for word in range(4096))
        price = sector.price(replace(seen, tally=once_each, instructions=sum(once_each)))
        self.assertGreater(price.microseconds, 28 * sum(once_each))
        self.assertLess(price.microseconds, 90 * sum(once_each))

    def test_a_run_that_was_not_counted_has_no_price(self):
        with self.assertRaisesRegex(ValueError, "not counted"):
            sector.price(sector.run([HERE], instructions_between_keys=1))

    def test_focals_price_replays(self):
        plain = sector.focal(["TYPE 2+2"])
        once = sector.focal(["TYPE 2+2"], counted=True)
        again = sector.focal(["TYPE 2+2"], counted=True)
        self.assertEqual(uncounted(once), plain)
        self.assertEqual(sum(once.tally), once.instructions)
        self.assertEqual(once, again)
        self.assertEqual(sector.price(once), sector.price(again))
        self.assertGreater(sector.price(once).seconds, 0)

    def test_focal_is_interrupted_as_often_as_it_executes_6101(self):
        # FOCAL's own way out of an interrupt passes 6101 once. It is the only other count of them the room has.
        seen = sector.focal(["TYPE 2+2"], counted=True)
        self.assertGreater(seen.tally[0o6101], 0)
        self.assertEqual(sector.price(seen).interrupts, seen.tally[0o6101])


if __name__ == "__main__":
    unittest.main()
