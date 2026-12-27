#!/usr/bin/env python3
"""Stands between one headless session and the model's service, and writes down every request whole. Outside the seal.

    wire.py <a file for the port> <a file for the requests>

The room starts a sitter with this in between, so that what she was given can
be read back afterwards and not taken on trust. For each request it writes
two lines: the method and path, then the body as sent. It writes no header
anywhere: the session's own key passes through in memory and is never kept.
What it writes holds the account's own identifiers, so it is never committed.
"""
import http.client
import http.server
import sys

UPSTREAM = "api.anthropic.com"
LOG = sys.argv[2]


class Wire(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _pass(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        with open(LOG, "ab") as log:
            log.write(self.command.encode() + b" " + self.path.encode() + b"\n" + body + b"\n")
        upstream = http.client.HTTPSConnection(UPSTREAM, timeout=600)
        headers = {name: value for name, value in self.headers.items() if name.lower() not in ("host", "content-length", "connection")}
        upstream.request(self.command, self.path, body=body or None, headers={**headers, "Host": UPSTREAM})
        answer = upstream.getresponse()
        self.send_response(answer.status)
        for name, value in answer.getheaders():
            if name.lower() not in ("transfer-encoding", "content-length", "connection"):
                self.send_header(name, value)
        self.send_header("Transfer-Encoding", "chunked")
        self.send_header("Connection", "close")
        self.end_headers()
        while True:
            piece = answer.read1(65536)
            if not piece:
                break
            self.wfile.write(b"%x\r\n" % len(piece) + piece + b"\r\n")
            self.wfile.flush()
        self.wfile.write(b"0\r\n\r\n")
        self.wfile.flush()
        upstream.close()
        self.close_connection = True

    do_GET = do_POST = do_PUT = do_DELETE = do_HEAD = _pass

    def log_message(self, *words):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Wire)
with open(sys.argv[1], "w") as paper:
    paper.write(str(server.server_address[1]))
server.serve_forever()
