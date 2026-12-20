"""How a campaign draw is made. Outside the seal.

The room commits and pushes a request that names each die and how a roll maps
to each face. Christopher then gives a number. The faces are computed from the
hash of the request's commit and his number, and written to the draw log.
"""
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from harness.draw import Refused, draw, roll

REQUEST = "outside/draws/0001-a-suitcase.toml"
LOG = "outside/draws.md"
A_SUITCASE = '''
draw = "A suitcase"

[[die]]
name = "suitcase"
sides = 6
[die.faces]
short = [1]
whole = [2, 3, 4, 5, 6]

[[die]]
name = "unit"
sides = 2
only_if = { die = "suitcase", face = "short" }
each = ["4004 #1", "4004 #2", "lot: resistors"]
[die.faces]
arrives = [1]
"does not arrive" = [2]
'''


class ADraw(unittest.TestCase):
    def setUp(self):
        room = tempfile.TemporaryDirectory()
        self.addCleanup(room.cleanup)
        quiet = mock.patch.dict(os.environ, {
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull,
            "GIT_AUTHOR_NAME": "the room", "GIT_AUTHOR_EMAIL": "room@example.invalid",
            "GIT_COMMITTER_NAME": "the room", "GIT_COMMITTER_EMAIL": "room@example.invalid",
        })
        quiet.start()
        self.addCleanup(quiet.stop)
        self.origin = os.path.join(room.name, "origin.git")
        self.repo = os.path.join(room.name, "repo")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", self.origin], check=True)
        subprocess.run(["git", "init", "-q", "-b", "main", self.repo], check=True)
        self.git("remote", "add", "origin", self.origin)
        self.write(LOG, "# The room's draw log\n\n## Draws made\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "The log")
        self.git("push", "-q", "-u", "origin", "main")

    def git(self, *words):
        return subprocess.run(["git", *words], cwd=self.repo, check=True, capture_output=True, text=True).stdout.strip()

    def write(self, path, text):
        path = os.path.join(self.repo, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as paper:
            paper.write(text)

    def request(self, text=A_SUITCASE, commit=True, push=True):
        self.write(REQUEST, text)
        if commit:
            self.git("add", REQUEST)
            self.git("commit", "-q", "-m", "A request")
        if commit and push:
            self.git("push", "-q")
        return self.git("log", "-1", "--format=%H", "--", REQUEST)

    def draw(self, number):
        return draw(REQUEST, number, repo=self.repo, log=LOG)

    def log(self):
        with open(os.path.join(self.repo, LOG), encoding="utf-8") as paper:
            return paper.read()

    def a_number_that_rolls(self, commit, wanted):
        """Search for a number as Christopher might: the test may look, the room may not."""
        return next(n for n in range(1, 1000) if (roll(commit, n, "suitcase", 6) == 1) == (wanted == "short"))

    def test_a_request_that_is_not_committed_is_refused(self):
        self.request(commit=False)
        with self.assertRaisesRegex(Refused, "not committed"):
            self.draw(7)

    def test_a_request_that_is_not_pushed_is_refused(self):
        self.request(push=False)
        with self.assertRaisesRegex(Refused, "not pushed"):
            self.draw(7)

    def test_a_request_changed_since_its_commit_is_refused(self):
        self.request()
        self.write(REQUEST, A_SUITCASE.replace("whole = [2, 3, 4, 5, 6]", "whole = [2, 3, 4, 5]"))
        with self.assertRaisesRegex(Refused, "changed since"):
            self.draw(7)

    def test_a_pushed_request_is_drawn_and_the_log_says_how(self):
        commit = self.request()
        number = self.a_number_that_rolls(commit, "whole")
        faces = self.draw(number)
        rolled = roll(commit, number, "suitcase", 6)
        self.assertEqual(faces, [("suitcase", rolled, "whole")])
        log = self.log()
        self.assertIn("### A suitcase", log)
        self.assertIn(f"`{REQUEST}`", log)
        self.assertIn(commit, log)
        self.assertIn(f"Christopher's number: {number}", log)
        self.assertIn(f"suitcase: {rolled} of 6, whole", log)

    def test_the_same_commit_and_number_always_give_the_same_roll(self):
        self.assertEqual(roll("abc", 7, "suitcase", 6), roll("abc", 7, "suitcase", 6))
        self.assertEqual({roll("abc", n, "suitcase", 6) for n in range(200)}, {1, 2, 3, 4, 5, 6})

    def test_a_second_draw_on_the_same_request_is_refused_whatever_the_number(self):
        self.request()
        self.draw(7)
        logged = self.log()
        with self.assertRaisesRegex(Refused, "already been drawn"):
            self.draw(8)
        self.assertEqual(self.log(), logged)

    def test_a_request_the_log_lists_as_waiting_can_still_be_drawn(self):
        self.write(LOG, f"# The room's draw log\n\n| `{REQUEST}` | waiting for a number |\n\n## Draws made\n")
        self.git("commit", "-q", "-am", "A request is waiting")
        self.git("push", "-q")
        self.request()
        self.assertEqual(len(self.draw(7)) >= 1, True)

    def test_a_request_drawn_once_stays_drawn_however_its_path_is_spelled(self):
        self.request()
        self.draw(7)
        for spelling in ("./" + REQUEST, os.path.join(self.repo, REQUEST), "outside/../" + REQUEST):
            with self.assertRaisesRegex(Refused, "already been drawn"):
                draw(spelling, 8, repo=self.repo, log=LOG)

    def test_a_request_drawn_once_stays_drawn_after_it_is_committed_again(self):
        self.request()
        self.draw(7)
        self.request(A_SUITCASE + "\n# a second thought\n")
        with self.assertRaisesRegex(Refused, "already been drawn"):
            self.draw(8)

    def test_a_die_that_hangs_on_another_is_not_rolled_unless_that_face_came_up(self):
        commit = self.request()
        faces = self.draw(self.a_number_that_rolls(commit, "whole"))
        self.assertEqual([die for die, _, _ in faces], ["suitcase"])
        self.assertIn("unit: not rolled", self.log())

    def test_in_a_short_suitcase_each_unit_is_rolled_by_itself(self):
        commit = self.request()
        number = self.a_number_that_rolls(commit, "short")
        faces = self.draw(number)
        self.assertEqual([die for die, _, _ in faces], ["suitcase", "unit: 4004 #1", "unit: 4004 #2", "unit: lot: resistors"])
        for die, rolled, face in faces[1:]:
            self.assertEqual(rolled, roll(commit, number, die, 2))
            self.assertEqual(face, "arrives" if rolled == 1 else "does not arrive")
            self.assertIn(f"{die}: {rolled} of 2, {face}", self.log())

    def test_a_die_with_a_side_that_maps_to_no_face_is_refused(self):
        self.request(A_SUITCASE.replace("whole = [2, 3, 4, 5, 6]", "whole = [2, 3, 4, 5]"))
        with self.assertRaisesRegex(Refused, "side 6 of suitcase"):
            self.draw(7)

    def test_a_die_with_a_side_that_maps_to_two_faces_is_refused(self):
        self.request(A_SUITCASE.replace("short = [1]", "short = [1, 2]"))
        with self.assertRaisesRegex(Refused, "side 2 of suitcase"):
            self.draw(7)

    def test_a_number_that_is_not_a_whole_number_is_refused(self):
        self.request()
        with self.assertRaisesRegex(Refused, "whole number"):
            self.draw("seven")


if __name__ == "__main__":
    unittest.main()
