"""FOUNDING.md put in order. Outside the seal.

On 29 December 2026 the diary that was section 10 of FOUNDING.md moved to LOG.md, on Christopher's word, in one
commit that changed no rule. These checks hold that move to its word: the log has the section as it stood, and
every line of it that carries a mark is still in FOUNDING.md, in its own words, under its entry's number.
"""
import hashlib
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
AS_IT_STOOD = "77d459afefbea8e7a6c569166028faeb428bd12f7f706b3f3afdfff99b2f6388"
BEGINS, ENDS = "<!-- section 10 as it stood begins -->\n", "<!-- section 10 as it stood ends -->\n"
MARK = re.compile(r"\*\*\[(settled|proposed|open)\]\*\*")


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as paper:
        return paper.read()


def moved():
    """The part of the log that was section 10, with its entries' numbers on."""
    log = read("LOG.md")
    return log[log.index(BEGINS) + len(BEGINS):log.index(ENDS)]


def entries(text):
    return dict(re.findall(r"(?m)^### (\d+)\. (.*)$", text))


class TheLog(unittest.TestCase):
    def test_it_holds_section_10_as_it_stood_with_only_a_number_put_on_each_entry(self):
        stood = re.sub(r"(?m)^### \d+\. ", "### ", moved())
        self.assertEqual(hashlib.sha256(stood.encode()).hexdigest(), AS_IT_STOOD)

    def test_its_entries_are_numbered_from_one_with_none_left_out(self):
        numbers = [int(number) for number in entries(read("LOG.md"))]
        self.assertEqual(numbers, list(range(1, len(numbers) + 1)))
        self.assertGreaterEqual(len(numbers), 26)


class TheRulesStayed(unittest.TestCase):
    def test_every_marked_line_of_the_diary_is_still_in_founding_in_its_own_words(self):
        founding = set(read("FOUNDING.md").split("\n"))
        gone = [line for line in moved().split("\n") if MARK.search(line) and line not in founding]
        self.assertEqual(gone, [])

    def test_every_entry_named_in_section_10_is_an_entry_of_the_log_by_number_and_title(self):
        founding, log = read("FOUNDING.md"), entries(read("LOG.md"))
        named = re.findall(r"(?m)^### From entry (\d+)\. (.*)$", founding)
        self.assertGreater(len(named), 10)
        for number, title in named:
            self.assertEqual(log.get(number), title)

    def test_founding_is_no_longer_a_diary(self):
        founding = read("FOUNDING.md")
        section = founding[founding.index("## 10. What is already known"):founding.index("## 11. Spikes still needed")]
        unmarked = [line for line in section.split("\n") if re.match(r"- (Verified|Finding)\b", line) and not MARK.search(line)]
        self.assertEqual(unmarked, [])
        self.assertLess(len(section), 80000)


if __name__ == "__main__":
    unittest.main()
