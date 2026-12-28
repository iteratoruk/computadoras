"""The shelf's fetch names itself honestly, and a refusal is a refusal. Outside the seal.

The room fetches the maker's books from where they were read. A host may refuse
an automated reader. The rule of 28 December 2026: a lookup names itself
honestly. A request that is refused under an honest name is recorded as
refused, and is not sent again under another name.

Nothing outside this machine is asked here. These checks ask a server of the
room's own, on this machine, which writes down every request it is sent.
"""
import hashlib
import http.server
import os
import tempfile
import threading
import unittest

from harness import shelf

A_SCAN = b"%PDF-1.4 a scan of the maker's book"


class AHost(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.server.asked.append((self.path, self.headers.get("User-Agent")))
        answer = self.server.answers.get(self.path, 404)
        self.send_response(answer)
        self.end_headers()
        if answer == 200:
            self.wfile.write(A_SCAN)

    def log_message(self, *args):
        pass


class TheShelfIsFetched(unittest.TestCase):
    def setUp(self):
        self.host = http.server.HTTPServer(("127.0.0.1", 0), AHost)
        self.host.asked, self.host.answers = [], {}
        threading.Thread(target=self.host.serve_forever, daemon=True).start()
        self.addCleanup(self.host.server_close)
        self.addCleanup(self.host.shutdown)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.scans, self.refusals = os.path.join(folder.name, "scans"), os.path.join(folder.name, "refusals.md")
        os.makedirs(self.scans)

    def a_book(self, file, answer, sha256=hashlib.sha256(A_SCAN).hexdigest()):
        self.host.answers["/" + file] = answer
        return {"file": file, "url": f"http://127.0.0.1:{self.host.server_port}/{file}", "sha256": sha256}

    def fetch(self, *books):
        return shelf.fetch(list(books), self.scans, self.refusals)

    def test_the_name_says_what_it_is_and_is_no_browsers(self):
        self.assertIn("automated", shelf.NAME)
        self.assertIn("curl", shelf.NAME)
        for a_browsers in ("Mozilla", "Chrome", "Safari", "Gecko", "compatible"):
            self.assertNotIn(a_browsers, shelf.NAME)

    def test_every_request_goes_out_under_that_one_name(self):
        self.fetch(self.a_book("a.pdf", 200), self.a_book("b.pdf", 403), self.a_book("c.pdf", 404))
        self.assertEqual(len(self.host.asked), 3)
        self.assertEqual({name for _, name in self.host.asked}, {shelf.NAME})

    def test_a_scan_that_comes_is_kept_and_checked_against_its_hash(self):
        told = self.fetch(self.a_book("a.pdf", 200))
        self.assertEqual((told.on_the_shelf, told.refused, told.wrong), (["a.pdf"], [], []))
        with open(os.path.join(self.scans, "a.pdf"), "rb") as kept:
            self.assertEqual(kept.read(), A_SCAN)

    def test_a_scan_that_differs_from_the_record_is_told(self):
        told = self.fetch(self.a_book("a.pdf", 200, sha256="0" * 64))
        self.assertEqual(told.on_the_shelf, [])
        self.assertEqual(len(told.wrong), 1)

    def test_a_scan_already_on_the_shelf_is_not_asked_for(self):
        with open(os.path.join(self.scans, "a.pdf"), "wb") as kept:
            kept.write(A_SCAN)
        told = self.fetch(self.a_book("a.pdf", 403))
        self.assertEqual((told.on_the_shelf, self.host.asked), (["a.pdf"], []))

    def test_a_refusal_is_told_as_a_refusal_with_the_answer_and_the_name_given(self):
        book = self.a_book("b.pdf", 403)
        told = self.fetch(book)
        self.assertEqual(told.refused, [(book["url"], 403, shelf.NAME)])
        self.assertEqual(told.on_the_shelf, [])
        self.assertFalse(os.path.exists(os.path.join(self.scans, "b.pdf")))

    def test_a_refused_request_is_sent_once_and_not_again(self):
        self.fetch(self.a_book("b.pdf", 403))
        self.assertEqual(self.host.asked, [("/b.pdf", shelf.NAME)])

    def test_a_refusal_is_written_into_the_record_of_refusals(self):
        book = self.a_book("b.pdf", 403)
        self.fetch(book)
        with open(self.refusals, encoding="utf-8") as record:
            written = record.read()
        self.assertIn(book["url"], written)
        self.assertIn("403", written)
        self.assertIn(shelf.NAME, written)

    def test_a_scan_that_is_not_there_is_not_a_refusal(self):
        told = self.fetch(self.a_book("c.pdf", 404))
        self.assertEqual((told.refused, len(told.wrong)), ([], 1))
        self.assertFalse(os.path.exists(self.refusals))

    def test_each_answer_that_means_no_to_this_reader_is_a_refusal(self):
        for answer in (401, 403, 429, 451):
            told = self.fetch(self.a_book(f"{answer}.pdf", answer))
            self.assertEqual([status for _, status, _ in told.refused], [answer])


if __name__ == "__main__":
    unittest.main()
