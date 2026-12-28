"""A round of material balance for cloth, in FOCAL of 1969 on the sector machine's stand-in. Outside the seal.

A rehearsal of the room's own. Nothing in it is Peter's, and nothing run in it exists in the fiction.
The sector offers each of twenty mills a quota of cloth. Each mill answers with what it takes, which
its capacity bounds, and the yarn that needs. The sector offers what was not placed again, until it is
placed, or no mill takes more, or the yarn runs out. The mills are the room's and are played by the room.
"""
import unittest

from harness import balance

MILLS = balance.mills("a fixed seed")
CAPACITY = sum(mill.capacity for mill in MILLS)
PLENTY = 10 ** 6


class TheRoundOnPaper(unittest.TestCase):
    """The same round worked by the room, to say what each mill is offered and what it answers."""

    def test_there_are_twenty_mills_and_the_same_seed_gives_the_same_twenty(self):
        self.assertEqual(len(MILLS), 20)
        self.assertEqual(MILLS, balance.mills("a fixed seed"))

    def test_a_target_every_mill_can_take_is_settled_in_one_round(self):
        told = balance.worked(MILLS, target=20 * min(mill.capacity for mill in MILLS), yarn=PLENTY)
        self.assertEqual((told.word, told.rounds), ("SETTLED", 1))

    def test_a_target_that_some_mills_cannot_take_is_offered_again_and_takes_more_rounds(self):
        told = balance.worked(MILLS, target=CAPACITY * 8 // 10 // 20 * 20, yarn=PLENTY)
        self.assertEqual(told.word, "SETTLED")
        self.assertGreater(told.rounds, 1)
        self.assertLess(told.unplaced * 100, told.target)

    def test_no_mill_is_ever_given_more_than_it_can_make(self):
        told = balance.worked(MILLS, target=CAPACITY * 8 // 10 // 20 * 20, yarn=PLENTY)
        for mill, taken in zip(MILLS, told.taken):
            self.assertLessEqual(taken, mill.capacity)

    def test_a_target_past_every_mills_capacity_ends_as_capacity_short(self):
        told = balance.worked(MILLS, target=CAPACITY * 2 // 20 * 20, yarn=PLENTY)
        self.assertEqual(told.word, "CAPACITY SHORT")
        self.assertEqual(told.placed, CAPACITY)

    def test_too_little_yarn_ends_as_yarn_short_in_the_first_round(self):
        told = balance.worked(MILLS, target=CAPACITY // 2 // 20 * 20, yarn=100)
        self.assertEqual((told.word, told.rounds), ("YARN SHORT", 1))


class TheRoundInFocal(unittest.TestCase):
    """FOCAL from the maker's tape, with the program typed at it and the mills' answers typed after."""

    @classmethod
    def setUpClass(cls):
        cls.target = CAPACITY * 8 // 10 // 20 * 20
        cls.paper = balance.worked(MILLS, cls.target, PLENTY)
        cls.seen = balance.in_focal(MILLS, cls.target, PLENTY)

    def test_focal_offers_each_mill_in_each_round_what_the_paper_says_to_the_metre(self):
        self.assertEqual(self.seen.offered, self.paper.offered)

    def test_focal_ends_on_the_same_word_after_the_same_rounds_with_the_same_cloth_placed(self):
        self.assertEqual((self.seen.word, self.seen.rounds, self.seen.placed), (self.paper.word, self.paper.rounds, self.paper.placed))

    def test_the_program_and_its_variables_fit_in_what_focal_leaves_free(self):
        self.assertGreater(balance.variables_left(), 0)


if __name__ == "__main__":
    unittest.main()
