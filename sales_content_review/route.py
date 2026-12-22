"""Route private editorial review using stable IDs, current access and independent pins."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

from .local import Invalid, Record, decode, exact, integer, require

ORDER = ("WITHHOLD", "REWRITE", "COMPARE", "RELINK")
LIMIT = 2**53 - 1


def fingerprint(value: object) -> str:
    body = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(body.encode("utf8")).hexdigest()


def checked_id(v: object) -> str:
    require(isinstance(v, str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_.-]{0,47}", v))
    return str(v)


def check_source(m: Record, now: int) -> None:
    exact(m, "schema scope source permitted status observed retrieved until earlier later delta_sha256 drafts")
    checked_id(m["scope"])
    checked_id(m["source"])
    require(m["schema"] == "permitted-source/1" and m["permitted"] is True and m["status"] == "OBSERVED",
            "unavailable")
    integer(now, 0, LIMIT)
    require(integer(m["observed"], 0, LIMIT) <= integer(m["retrieved"], 0, LIMIT) <= now <
            integer(m["until"], 1, LIMIT), "unavailable")


def route(m: Record, delta: Record, now: int) -> Record:
    check_source(m, now)
    exact(delta, "schema source scope authority checked until earlier later claims")
    require(delta["schema"] == "claim-delta/1" and delta["authority"] == "none"
            and fingerprint(delta) == m["delta_sha256"] and
            all(delta[k] == m[k] for k in ("source", "scope", "earlier", "later")), "unavailable")
    require(m["retrieved"] <= integer(delta["checked"], 0, LIMIT) <= now <
            integer(delta["until"], 1, LIMIT), "unavailable")
    for key in ("earlier", "later"):
        edition = exact(m[key], "id sha256")
        checked_id(edition["id"])
        require(isinstance(edition["sha256"], str) and re.fullmatch("[a-f0-9]{64}", edition["sha256"]))
    require(m["earlier"]["id"] != m["later"]["id"])
    rows: dict[str, str] = {}
    require(isinstance(delta["claims"], list) and 1 <= len(delta["claims"]) <= 256)
    for r in delta["claims"]:
        exact(r, "claim before after meaning wording_changed action")
        key = checked_id(r["claim"])
        require(key not in rows and r["action"] in ORDER and type(r["wording_changed"]) is bool)
        require(r["meaning"] in ("CHANGED", "SAME", "UNCHECKED"))
        for field in ("before", "after"):
            span = r[field]
            if field == "after" and span is None:
                continue
            require(isinstance(span, list) and len(span) == 2)
            start = integer(span[0], 1, 2_000_000)
            integer(span[1], start, start + 15)
        expected = ("WITHHOLD" if r["after"] is None else "REWRITE" if r["meaning"] == "CHANGED"
                    else "COMPARE" if r["wording_changed"] and r["meaning"] != "SAME" else "RELINK")
        require(r["action"] == expected)
        rows[key] = expected
    drafts = m["drafts"]
    require(isinstance(drafts, dict) and 1 <= len(drafts) <= 256)
    work = []
    for draft, needs in sorted(drafts.items()):
        checked_id(draft)
        require(isinstance(needs, list) and 1 <= len(needs) <= 256)
        todo = {checked_id(k): rows.get(k, "WITHHOLD") for k in needs if isinstance(k, str)}
        require(len(todo) == len(needs))
        action = min(todo.values(), key=ORDER.index)
        work.append(dict(draft=draft, action=action, claims=todo))
    return dict(schema="draft-review/1", authority="none", source=m["source"], scope=m["scope"],
                checked=now, valid_before=min(delta["until"], m["until"]), work=work)


def main() -> int:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("manifest", type=Path)
    cli.add_argument("delta", type=Path)
    cli.add_argument("--at", type=int, required=True)
    cli.add_argument("--json", action="store_true")
    args = cli.parse_args()
    try:
        with args.manifest.open("rb") as f:
            m = decode(f.read(65537))
        check_source(m, args.at)
        with args.delta.open("rb") as f:
            result = route(m, decode(f.read(131073), 131072), args.at)
    except (Invalid, OSError, TypeError, KeyError, UnicodeError):
        print(json.dumps(dict(state="UNAVAILABLE", authority="none")) if args.json else
              "UNAVAILABLE. Ask the source owner for a current permitted pair and an independently checked register.")
        return 4
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in result["work"]:
            print(r["draft"], r["action"], "  ".join(f"{k} {v}" for k, v in r["claims"].items()))
        print("Recheck every draft before tick", result["valid_before"], "under the current access rule.")
    return 3 if any(r["action"] == "WITHHOLD" for r in result["work"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
