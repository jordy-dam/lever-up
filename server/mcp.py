"""Lever-up MCP-server: laat Claude je trainingen, eten en gewicht lezen.

Alleen lezen (SQLite in mode=ro), alleen standaardbibliotheek, praat MCP over stdio.
Draait in de sync-container op de Pi en wordt via ssh gestart, dus geen nieuwe poort:

  claude mcp add lever-up -- ssh pi docker exec -i lever-up-sync python /app/mcp.py

De database bewaart elke stand van de app; de tools lezen de laatste stand.
Datums in en uit zijn JJJJ-MM-DD.
"""
import json
import os
import sqlite3
import sys
from datetime import date, timedelta

DB_PATH = os.environ.get("DB_PATH", "/data/lever-up.db")
PROTOCOL = "2025-06-18"

RANGE = {
    "type": "object",
    "properties": {
        "van": {"type": "string", "description": "Begindatum JJJJ-MM-DD (standaard 28 dagen terug)"},
        "tot": {"type": "string", "description": "Einddatum JJJJ-MM-DD (standaard vandaag)"},
    },
}
TOOLS = [
    {
        "name": "overzicht",
        "description": "Profiel, huidig programma (sessies A en B), doel, trainingsdagen, uitrusting, "
        "vaardigheden en een weekoverzicht van de laatste weken: trainingen, extra kaarten, "
        "aantal maaltijden en gewicht. Begin hiermee.",
        "inputSchema": {
            "type": "object",
            "properties": {"weken": {"type": "integer", "description": "Aantal weken terug (standaard 4)"}},
        },
    },
    {
        "name": "trainingen",
        "description": "Gedane sessies per datum: sessie A/B, rondes totaal, per oefening rondes gedaan "
        "van gepland, het doel per ronde en gehaald: het aantal herhalingen of seconden per ronde "
        "(null bij sessies van voor v89: niet bijgehouden). Plus de extra kaarten (tussendoor-oefeningen, één ronde per kaart) met datum en oefening.",
        "inputSchema": RANGE,
    },
    {
        "name": "eten",
        "description": "Maaltijden als vrije tekst met datum en tijd, zoals Jordy ze invoerde. "
        "Geen calorieën: schat die zelf als dat nodig is en zeg dat het een schatting is.",
        "inputSchema": RANGE,
    },
    {
        "name": "gewicht",
        "description": "Alle gewichtsmetingen (kg) met datum.",
        "inputSchema": RANGE,
    },
]


def state(path=DB_PATH):
    db = sqlite3.connect("file:%s?mode=ro" % path, uri=True)
    try:
        row = db.execute(
            "SELECT json, received_at, (SELECT count(*) FROM states) FROM states "
            "ORDER BY updated_at DESC, id DESC LIMIT 1"
        ).fetchone()
    finally:
        db.close()
    if not row:
        return {}, None, 0
    return json.loads(row[0]), row[1], row[2]


def span(args):
    tot = args.get("tot") or date.today().isoformat()
    van = args.get("van") or (date.fromisoformat(tot) - timedelta(days=27)).isoformat()
    date.fromisoformat(van), date.fromisoformat(tot)  # ValueError bij een verkeerde datum
    return van, tot


def within(d, van, tot):
    return van <= (d or "")[:10] <= tot


def week(d):
    y, w, _ = date.fromisoformat(d[:10]).isocalendar()
    return "%d-W%02d" % (y, w)


DAYS = ["zo", "ma", "di", "wo", "do", "vr", "za"]


def overzicht(s, args, meta):
    weken = max(1, min(int(args.get("weken") or 4), 52))
    start = date.today() - timedelta(days=date.today().weekday() + 7 * (weken - 1))
    per = {}
    for i in range(weken):
        d = start + timedelta(weeks=i)
        per[week(d.isoformat())] = {"week": week(d.isoformat()), "vanaf": d.isoformat(),
                                    "trainingen": 0, "rondes": 0, "extra": 0, "maaltijden": 0, "gewicht": []}
    for x in s.get("sessions") or []:
        w = per.get(week(x["date"]))
        if w:
            w["trainingen"] += 1
            w["rondes"] += x.get("sets") or 0
    for d in s.get("cardLog") or []:
        w = per.get(week(d))
        if w:
            w["extra"] += 1
    for m in s.get("meals") or []:
        w = per.get(week(m["at"]))
        if w:
            w["maaltijden"] += 1
    for g in s.get("weights") or []:
        w = per.get(week(g["date"]))
        if w:
            w["gewicht"].append(g["kg"])
    st = s.get("settings") or {}
    plan = s.get("plan") or {}
    return {
        "stand_van": meta[0],
        "standen_bewaard": meta[1],
        "naam": (s.get("profile") or {}).get("name"),
        "programma": s.get("program"),
        "sessies": {k: [{"oefening": e.get("n"), "rondes": e.get("sets"), "herhalingen": e.get("reps"),
                         "per": e.get("per")} for e in v] for k, v in plan.items()},
        "doel": s.get("goal"),
        "trainingsdagen": [DAYS[int(d) % 7] for d in (st.get("days") or [1, 3, 5])],
        "rust_seconden": st.get("rest"),
        "uitrusting": {"parallettes": True, "stang": bool(st.get("bar")), "ringen": bool(st.get("rings"))},
        "vaardigheden": s.get("skills") or {},
        "totaal": {"trainingen": len(s.get("sessions") or []), "extra": len(s.get("cardLog") or []),
                   "maaltijden": len(s.get("meals") or []), "metingen": len(s.get("weights") or [])},
        "per_week": list(per.values()),
    }


def trainingen(s, args, meta):
    van, tot = span(args)
    out = [{"datum": x["date"], "sessie": x.get("type"), "rondes": x.get("sets"),
            "oefeningen": [{"oefening": e.get("n"), "gedaan": e.get("d"), "gepland": e.get("s"),
                            "doel": e.get("r"), "gehaald": e.get("g")} for e in x.get("ex") or []]}
           for x in s.get("sessions") or [] if within(x.get("date"), van, tot)]
    # cardEx (sinds v70) zegt welke oefening; oudere kaarten hebben alleen een datum in cardLog
    extra = [{"datum": x["date"], "oefening": x.get("n")} for x in s.get("cardEx") or [] if within(x.get("date"), van, tot)]
    named = sum(1 for x in s.get("cardEx") or [])
    extra += [{"datum": d, "oefening": None} for d in (s.get("cardLog") or [])[:max(0, len(s.get("cardLog") or []) - named)]
              if within(d, van, tot)]
    extra.sort(key=lambda x: x["datum"])
    return {"van": van, "tot": tot, "sessies": out, "extra_kaarten": extra}


def eten(s, args, meta):
    van, tot = span(args)
    out = [{"datum": m["at"][:10], "tijd": m["at"][11:16], "wat": m.get("t")}
           for m in s.get("meals") or [] if within(m.get("at"), van, tot)]
    out.sort(key=lambda m: (m["datum"], m["tijd"]))
    return {"van": van, "tot": tot, "maaltijden": out}


def gewicht(s, args, meta):
    van, tot = span(args)
    out = [{"datum": g["date"], "kg": g["kg"]} for g in s.get("weights") or [] if within(g.get("date"), van, tot)]
    out.sort(key=lambda g: g["datum"])
    return {"van": van, "tot": tot, "metingen": out}


HANDLERS = {"overzicht": overzicht, "trainingen": trainingen, "eten": eten, "gewicht": gewicht}


def call(name, args, path=DB_PATH):
    if name not in HANDLERS:
        raise KeyError(name)
    s, received, count = state(path)
    if not s:
        return {"leeg": True, "uitleg": "Er staat nog geen stand van de app op de Pi."}
    return HANDLERS[name](s, args or {}, (received, count))


def handle(msg, path=DB_PATH):
    """Eén JSON-RPC-bericht afhandelen; None als er geen antwoord hoort (notificatie)."""
    mid, method = msg.get("id"), msg.get("method")
    if mid is None:
        return None
    if method == "initialize":
        res = {"protocolVersion": (msg.get("params") or {}).get("protocolVersion") or PROTOCOL,
               "capabilities": {"tools": {}},
               "serverInfo": {"name": "lever-up", "version": "1.0.0"},
               "instructions": "Trainingen, eten en gewicht uit Jordy's Lever-up-app. Alleen lezen. "
                               "Begin met overzicht."}
    elif method == "ping":
        res = {}
    elif method == "tools/list":
        res = {"tools": TOOLS}
    elif method == "tools/call":
        p = msg.get("params") or {}
        try:
            data = call(p.get("name"), p.get("arguments"), path)
            res = {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False, indent=1)}]}
        except KeyError:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": "onbekende tool"}}
        except (ValueError, sqlite3.Error) as e:
            res = {"content": [{"type": "text", "text": "Fout: %s" % e}], "isError": True}
    else:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "onbekende methode"}}
    return {"jsonrpc": "2.0", "id": mid, "result": res}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            out = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        else:
            out = handle(msg)
        if out is not None:
            sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
