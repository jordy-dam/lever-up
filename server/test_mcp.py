"""Tests voor de MCP-server. Draaien: python3 -m unittest discover server"""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(__file__))
import mcp  # noqa: E402
import sync  # noqa: E402

D = lambda n: (date.today() - timedelta(days=n)).isoformat()  # noqa: E731


def put(path, state):
    db = sync.connect(path)
    db.execute("INSERT INTO states(updated_at, received_at, json) VALUES (?,?,?)",
               (state["updatedAt"], "2026-12-15T12:00:00+00:00", json.dumps(state)))
    db.commit()
    db.close()


class McpTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "t.db")
        sync.connect(self.db).close()

    def tearDown(self):
        self.tmp.cleanup()

    def tool(self, name, args=None):
        out = mcp.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                          "params": {"name": name, "arguments": args or {}}}, self.db)
        return json.loads(out["result"]["content"][0]["text"])

    def test_empty_db_says_so(self):
        self.assertTrue(self.tool("overzicht")["leeg"])

    def test_reads_latest_state_only(self):
        put(self.db, {"updatedAt": 1, "plan": {}, "meals": [{"at": D(0) + "T08:00", "t": "oud"}]})
        put(self.db, {"updatedAt": 2, "plan": {}, "meals": [{"at": D(0) + "T08:00", "t": "nieuw"}]})
        self.assertEqual([m["wat"] for m in self.tool("eten")["maaltijden"]], ["nieuw"])

    def test_date_range_filters_and_sorts(self):
        put(self.db, {"updatedAt": 1, "plan": {}, "meals": [
            {"at": D(1) + "T19:00", "t": "pasta"}, {"at": D(1) + "T08:00", "t": "yoghurt"},
            {"at": D(40) + "T12:00", "t": "te oud"}]})
        self.assertEqual([m["wat"] for m in self.tool("eten")["maaltijden"]], ["yoghurt", "pasta"])
        self.assertEqual(len(self.tool("eten", {"van": D(60)})["maaltijden"]), 3)

    def test_bad_date_is_tool_error_not_crash(self):
        put(self.db, {"updatedAt": 1, "plan": {}})
        out = mcp.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                          "params": {"name": "eten", "arguments": {"van": "gisteren"}}}, self.db)
        self.assertTrue(out["result"]["isError"])

    def test_overview_counts_per_week(self):
        put(self.db, {"updatedAt": 1, "program": "Thuis, fase 1",
                      "plan": {"A": [{"n": "Plank", "sets": 3, "reps": "30s"}]},
                      "sessions": [{"date": D(0), "type": "A", "sets": 12, "ex": [{"n": "Plank", "d": 3, "s": 3}]}],
                      "cardLog": [D(0)], "weights": [{"date": D(0), "kg": 80.5}],
                      "settings": {"days": [1, 3, 5], "bar": False}})
        o = self.tool("overzicht", {"weken": 2})
        now = o["per_week"][-1]
        self.assertEqual((now["trainingen"], now["rondes"], now["extra"], now["gewicht"]), (1, 12, 1, [80.5]))
        self.assertEqual(o["trainingsdagen"], ["ma", "wo", "vr"])
        self.assertEqual(o["sessies"]["A"][0]["oefening"], "Plank")
        self.assertEqual(self.tool("trainingen")["sessies"][0]["oefeningen"][0]["gedaan"], 3)

    def test_missed_reps_visible_and_old_sessions_unknown(self):
        """Gemiste herhalingen moeten zichtbaar zijn; oude sessies mogen niet als gehaald gelden."""
        put(self.db, {"updatedAt": 1, "sessions": [
            {"date": D(0), "type": "A", "sets": 6, "ex": [{"n": "Push-ups", "d": 3, "s": 3, "r": "8", "g": [8, 7, 6]},
                                                          {"n": "Plank", "d": 3, "s": 3, "r": "30s"}]}]})
        new, old = self.tool("trainingen")["sessies"][0]["oefeningen"]
        self.assertEqual((new["doel"], new["gehaald"]), ("8", [8, 7, 6]))
        self.assertIsNone(old["gehaald"])

    def test_extra_cards_named_after_v70_unnamed_before(self):
        put(self.db, {"updatedAt": 1, "plan": {}, "cardLog": [D(2), D(1), D(0)],
                      "cardEx": [{"date": D(1), "n": "Plank"}, {"date": D(0), "n": "Squats"}]})
        ex = self.tool("trainingen")["extra_kaarten"]
        self.assertEqual([(x["datum"], x["oefening"]) for x in ex], [(D(2), None), (D(1), "Plank"), (D(0), "Squats")])

    def test_database_is_never_written(self):
        put(self.db, {"updatedAt": 1, "plan": {}})
        with self.assertRaises(sqlite3.OperationalError):
            db = sqlite3.connect("file:%s?mode=ro" % self.db, uri=True)
            db.execute("DELETE FROM states")

    def test_stdio_protocol(self):
        put(self.db, {"updatedAt": 1, "plan": {}})
        msgs = [{"jsonrpc": "2.0", "id": 1, "method": "initialize",
                 "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "t"}}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                {"jsonrpc": "2.0", "id": 3, "method": "nope"}]
        p = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "mcp.py")],
                           input="\n".join(json.dumps(m) for m in msgs) + "\n", capture_output=True, text=True,
                           env=dict(os.environ, DB_PATH=self.db), timeout=10)
        out = [json.loads(line) for line in p.stdout.splitlines()]
        self.assertEqual([o["id"] for o in out], [1, 2, 3])  # notificatie krijgt geen antwoord
        self.assertEqual(out[0]["result"]["serverInfo"]["name"], "lever-up")
        self.assertEqual({t["name"] for t in out[1]["result"]["tools"]}, {"overzicht", "trainingen", "eten", "gewicht"})
        self.assertEqual(out[2]["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
