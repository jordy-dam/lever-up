"""Tests voor de sync-server. Draaien: python3 -m unittest discover server"""
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
import sync as server  # noqa: E402

APP = "https://jordy-dam.github.io"


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.httpd = server.serve(os.path.join(self.tmp.name, "t.db"), 0)
        self.base = "http://127.0.0.1:%d" % self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.tmp.cleanup()

    def req(self, method, path, body=None, origin=APP, header=True):
        h = {"Content-Type": "application/json"}
        if origin:
            h["Origin"] = origin
        if header:
            h["X-Lever-Up"] = "1"
        data = json.dumps(body).encode() if body is not None else None
        r = urllib.request.Request(self.base + path, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(r) as resp:
                raw = resp.read()
                return resp.status, (json.loads(raw) if raw else None), resp.headers
        except urllib.error.HTTPError as e:
            raw = e.read()
            return e.code, (json.loads(raw) if raw else None), e.headers

    def state(self, ts, sessions=0):
        return {"updatedAt": ts, "plan": {"A": [], "B": []}, "sessions": [{"date": "2026-12-15"}] * sessions}

    def test_round_trip(self):
        self.assertEqual(self.req("GET", "/api/state")[0], 204)
        self.assertEqual(self.req("PUT", "/api/state", self.state(100, 2))[0], 200)
        code, body, _ = self.req("GET", "/api/state")
        self.assertEqual((code, len(body["sessions"])), (200, 2))

    def test_older_state_never_overwrites_newer(self):
        # Een tweede toestel met oude data mag de nieuwste training niet wissen.
        self.req("PUT", "/api/state", self.state(200, 5))
        code, body, _ = self.req("PUT", "/api/state", self.state(100, 0))
        self.assertEqual(code, 409)
        self.assertEqual(len(body["sessions"]), 5)
        self.assertEqual(len(self.req("GET", "/api/state")[1]["sessions"]), 5)

    def test_history_is_kept(self):
        # Elke stand blijft bewaard, zodat een fout in de app terug te draaien is.
        for ts in (1, 2, 3):
            self.req("PUT", "/api/state", self.state(ts))
        db = server.connect(os.path.join(self.tmp.name, "t.db"))
        self.assertEqual(db.execute("SELECT count(*) FROM states").fetchone()[0], 3)

    def test_other_site_cannot_read_or_write(self):
        self.assertEqual(self.req("PUT", "/api/state", self.state(5), origin="https://evil.example")[0], 403)
        self.assertEqual(self.req("GET", "/api/state", origin="https://evil.example")[0], 403)
        self.assertEqual(self.req("OPTIONS", "/api/state", origin="https://evil.example")[0], 403)

    def test_write_needs_custom_header(self):
        # Zonder de eigen header zou een simpel formulier ergens anders kunnen schrijven.
        self.assertEqual(self.req("PUT", "/api/state", self.state(5), header=False)[0], 403)

    def test_cors_for_app(self):
        code, _, h = self.req("OPTIONS", "/api/state")
        self.assertEqual(code, 204)
        self.assertEqual(h["Access-Control-Allow-Origin"], APP)
        self.assertIn("X-Lever-Up", h["Access-Control-Allow-Headers"])

    def test_browser_on_pi_address_goes_to_app(self):
        # Wie het Pi-adres opent, krijgt de app en geen JSON-foutmelding.
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a, **k):
                return None
        opener = urllib.request.build_opener(NoRedirect)
        for path in ("/", "/lever-up.html"):
            try:
                opener.open(self.base + path)
                self.fail("geen redirect")
            except urllib.error.HTTPError as e:
                self.assertEqual(e.code, 302)
                self.assertEqual(e.headers["Location"], server.APP_URL)

    def test_rejects_garbage(self):
        self.assertEqual(self.req("PUT", "/api/state", {"updatedAt": 1})[0], 400)
        self.assertEqual(self.req("PUT", "/api/state", {"plan": {}})[0], 400)


if __name__ == "__main__":
    unittest.main()
