"""How a campaign draw is made. Outside the seal.

The room commits and pushes a request that names each die and how a roll maps
to each face. In a second commit it lists the request in the draw log as
waiting for a number, which records that Christopher has been asked, and pushes
that. Christopher then gives a number: six throws of a die, in order. The faces
are computed from the hash of the request's commit and his number, and written
to the draw log.
"""
import itertools
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from harness.draw import Refused, draw, roll

REQUEST = "outside/draws/0001-a-suitcase.toml"
ANOTHER_REQUEST = "outside/draws/0002-another-suitcase.toml"
LOG = "outside/draws.md"
NOBODY_WAITS = "| None | | |"
NOTHING_DUE = "| Nothing | | |"
A_LOG = f"""# The room's draw log

## Requests waiting for a number

| Request | Applies | Note |
|---|---|---|
{NOBODY_WAITS}

## Draws due later, with no request yet

| Draw | When it applies | Note |
|---|---|---|
{NOTHING_DUE}

## Draws made
"""
SIX_THROWS = "352614"
SIX_OTHER_THROWS = "111111"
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
        self.write(LOG, A_LOG)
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

    def request(self, text=A_SUITCASE, commit=True, push=True, ask=True):
        self.write(REQUEST, text)
        if commit:
            self.git("add", REQUEST)
            self.git("commit", "-q", "-m", "A request")
        if commit and push:
            self.git("push", "-q")
        if commit and push and ask:
            self.ask()
        return self.git("log", "-1", "--format=%H", "--", REQUEST)

    def row(self, request=REQUEST):
        return f"| `{request}` | The start of week 1 | Christopher is asked for a number. |"

    def ask(self, push=True, request=REQUEST, where=NOBODY_WAITS):
        """Record the asking as the room does: a commit of its own that lists the request as waiting."""
        self.write(LOG, self.log().replace(where, self.row(request)))
        self.git("add", LOG)
        self.git("commit", "-q", "-m", "Christopher is asked for a number")
        if push:
            self.git("push", "-q")
        return self.git("log", "-1", "--format=%H")

    def refuses(self, why):
        logged = self.log()
        with self.assertRaisesRegex(Refused, why):
            self.draw(SIX_THROWS)
        self.assertEqual(self.log(), logged)

    def draw(self, number):
        return draw(REQUEST, number, repo=self.repo, log=LOG)

    def log(self):
        with open(os.path.join(self.repo, LOG), encoding="utf-8") as paper:
            return paper.read()

    def a_number_that_rolls(self, commit, wanted):
        """Search for a number as Christopher might: the test may look, the room may not."""
        every_six_throws = ("".join(throws) for throws in itertools.product("123456", repeat=6))
        return next(n for n in every_six_throws if (roll(commit, n, "suitcase", 6) == 1) == (wanted == "short"))

    def test_a_request_that_is_not_committed_is_refused(self):
        self.request(commit=False)
        with self.assertRaisesRegex(Refused, "not committed"):
            self.draw(SIX_THROWS)

    def test_a_request_that_is_not_pushed_is_refused(self):
        self.request(push=False)
        with self.assertRaisesRegex(Refused, "not pushed"):
            self.draw(SIX_THROWS)

    def test_a_request_changed_since_its_commit_is_refused(self):
        self.request()
        self.write(REQUEST, A_SUITCASE.replace("whole = [2, 3, 4, 5, 6]", "whole = [2, 3, 4, 5]"))
        with self.assertRaisesRegex(Refused, "changed since"):
            self.draw(SIX_THROWS)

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
        self.assertEqual(roll("abc", SIX_THROWS, "suitcase", 6), roll("abc", SIX_THROWS, "suitcase", 6))
        self.assertEqual({roll("abc", n, "suitcase", 6) for n in range(200)}, {1, 2, 3, 4, 5, 6})

    def test_a_second_draw_on_the_same_request_is_refused_whatever_the_number(self):
        self.request()
        self.draw(SIX_THROWS)
        logged = self.log()
        with self.assertRaisesRegex(Refused, "already been drawn"):
            self.draw(SIX_OTHER_THROWS)
        self.assertEqual(self.log(), logged)

    def test_a_request_the_log_lists_as_waiting_can_still_be_drawn(self):
        self.request()
        self.assertIn(self.row(), self.log())
        self.assertEqual(len(self.draw(SIX_THROWS)) >= 1, True)

    def test_a_request_that_nobody_was_asked_about_is_refused(self):
        self.request(ask=False)
        self.refuses("no later commit records that Christopher was asked")

    def test_an_asking_that_is_not_pushed_is_refused(self):
        self.request(ask=False)
        self.ask(push=False)
        self.refuses("asking .* is committed but not pushed")

    def test_an_asking_that_is_not_committed_is_refused(self):
        self.request(ask=False)
        self.write(LOG, self.log().replace(NOBODY_WAITS, self.row()))
        self.refuses("no later commit records that Christopher was asked")

    def test_an_asking_recorded_in_the_request_s_own_commit_is_refused(self):
        self.write(LOG, self.log().replace(NOBODY_WAITS, self.row()))
        self.git("add", LOG)
        self.request(ask=False)
        self.refuses("no later commit records that Christopher was asked")

    def unrelated(self):
        self.write("something-else.txt", "nothing to do with the request\n")
        self.git("add", "something-else.txt")
        self.git("commit", "-q", "-m", "Something else")
        self.git("push", "-q")

    def test_an_asking_in_the_request_s_own_commit_is_not_made_good_by_a_later_commit_of_something_else(self):
        self.write(LOG, self.log().replace(NOBODY_WAITS, self.row()))
        self.git("add", LOG)
        self.request(ask=False)
        self.unrelated()
        self.refuses("no later commit records that Christopher was asked")

    def test_a_request_changed_after_the_asking_is_not_made_good_by_a_later_commit_of_something_else(self):
        self.request()
        self.request(A_SUITCASE + "\n# a second thought\n", ask=False)
        self.unrelated()
        self.refuses("no later commit records that Christopher was asked")

    def test_an_asking_for_another_request_is_refused(self):
        self.request(ask=False)
        self.ask(request=ANOTHER_REQUEST)
        self.refuses("no later commit records that Christopher was asked")

    def test_a_request_the_log_names_elsewhere_than_as_waiting_is_refused(self):
        self.request(ask=False)
        self.ask(where=NOTHING_DUE)
        self.refuses("no later commit records that Christopher was asked")

    def test_a_request_changed_after_the_asking_is_refused_until_it_is_asked_again(self):
        self.request()
        self.request(A_SUITCASE + "\n# a second thought\n", ask=False)
        self.refuses("no later commit records that Christopher was asked")

    def test_the_log_names_the_first_commit_that_recorded_the_asking(self):
        commit = self.request(ask=False)
        asking = self.ask()
        self.write("outside/calendar.md", "# The weeks\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "Other work")
        self.git("push", "-q")
        self.draw(SIX_THROWS)
        self.assertNotEqual(asking, commit)
        self.assertIn(f"- Commit of the request: `{commit}`", self.log())
        self.assertIn(f"- Commit that recorded the asking: `{asking}`", self.log())
        self.assertIn(f"suitcase: {roll(commit, SIX_THROWS, 'suitcase', 6)} of 6", self.log())

    def test_a_request_drawn_once_stays_drawn_however_its_path_is_spelled(self):
        self.request()
        self.draw(SIX_THROWS)
        for spelling in ("./" + REQUEST, os.path.join(self.repo, REQUEST), "outside/../" + REQUEST):
            with self.assertRaisesRegex(Refused, "already been drawn"):
                draw(spelling, SIX_OTHER_THROWS, repo=self.repo, log=LOG)

    def test_a_request_drawn_once_stays_drawn_after_it_is_committed_again(self):
        self.request()
        self.draw(SIX_THROWS)
        self.request(A_SUITCASE + "\n# a second thought\n", ask=False)
        with self.assertRaisesRegex(Refused, "already been drawn"):
            self.draw(SIX_OTHER_THROWS)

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
            self.draw(SIX_THROWS)

    def test_a_die_with_a_side_that_maps_to_two_faces_is_refused(self):
        self.request(A_SUITCASE.replace("short = [1]", "short = [1, 2]"))
        with self.assertRaisesRegex(Refused, "side 2 of suitcase"):
            self.draw(SIX_THROWS)

    def test_a_number_that_is_not_six_throws_of_a_die_is_refused(self):
        self.request()
        for not_six_throws in ("seven", "7", "35261", "3526141", "352617", "352610", "-35261"):
            with self.assertRaisesRegex(Refused, "six throws of a die"):
                self.draw(not_six_throws)

    def test_six_throws_may_be_written_with_spaces_between_them(self):
        commit = self.request()
        self.draw("3 5 2 6 1 4")
        self.assertIn("Christopher's number: 352614", self.log())
        self.assertIn(f"suitcase: {roll(commit, '352614', 'suitcase', 6)} of 6", self.log())

    def test_a_request_withdrawn_before_its_number_is_given_is_never_drawn(self):
        self.request()
        self.git("rm", "-q", REQUEST)
        self.git("commit", "-q", "-m", "Withdrawn: it named the wrong order")
        self.git("push", "-q")
        with self.assertRaisesRegex(Refused, "withdrawn"):
            self.draw(SIX_THROWS)


if __name__ == "__main__":
    unittest.main()
