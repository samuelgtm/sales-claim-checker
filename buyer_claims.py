"""Compare a structured claim card with confirmed buyer evidence and the editorial register."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sales_content_review.local import Invalid, decode, exact, integer, require
from sales_content_review.route import checked_id, route


def timestamp(value):
    require(type(value) is str and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", value), "clock")
    return datetime.fromisoformat(value)


def digest(raw):
    return sha256(raw).hexdigest()


def evidence(card, receipt_bytes, body, at):
    require(digest(receipt_bytes) == card["receipt_sha256"], "receipt_changed")
    receipt = decode(receipt_bytes, 262144)
    require(receipt["schema"] == "reply-evidence/1" and receipt["state"] == "REVIEW" and not receipt["issues"]
            and all(receipt[k] == card[k] for k in ("workspace", "case_id", "source", "edition"))
            and receipt["authority"] == "none" and receipt["external_actions"] == 0 and receipt["send"] is False
            and receipt["write"] is False and receipt["reviewer"] and
            re.fullmatch("[a-f0-9]{64}", receipt["confirmation_sha256"]), "unconfirmed_receipt")
    require(timestamp(receipt["as_of"]) <= timestamp(receipt["at"]) <= timestamp(at)
            < timestamp(receipt["expires_at"]), "access_window")
    require(digest(body) == receipt["source_sha256"], "message_changed")
    evaluation = receipt["evaluation"]
    require(evaluation["schema"] == "reply-desk/1" and evaluation["authority"] == "none"
            and evaluation["actions"] == 0 and len(evaluation["rows"]) == 1, "desk")
    row = evaluation["rows"][0]
    require(row["case_id"] == card["case_id"] and row["coverage"] == "covered"
            and row["send"] is False and row["write"] is False and row["decision"] in ("ROUTE", "REVIEW")
            and row["stop"] == receipt["stop"] and row["stop"] in ("clear", "marketing"), "desk_hold")
    values, citations, seen, intents = {}, {}, set(), set()
    for item in receipt["findings"]:
        key = item["id"]
        require(key not in seen and type(item["superseded"]) is bool, "duplicate")
        seen.add(key)
        span = exact(item["span"], "start end sha256")
        start = integer(span["start"], 0, len(body)-1)
        end = integer(span["end"], start+1, len(body))
        phrase = body[start:end]
        require(digest(phrase) == span["sha256"], "changed_span")
        if item["superseded"]:
            require(key not in receipt["confirmed"], "superseded")
            continue
        require(key in receipt["confirmed"], "unreviewed")
        field, value = item["field"], item["value"]
        if field == "intent":
            intents.add(value)
            continue
        require(field not in values and isinstance(value, str), "competing_evidence")
        if field == "sso":
            require(value in ("yes", "no"), "sso")
        else:
            require(value.isascii() and value.isdigit() and re.fullmatch(
                re.escape(value) + r"\s+[a-z]+", phrase.decode("utf-8"), re.IGNORECASE), "quantity")
        values[field] = value
        citations[field] = dict(candidate=key, start=start, end=end)
    require(set(receipt["confirmed"]) <= seen and "stop_all" not in intents and
            ("stop_campaign" not in intents or receipt["stop"] == "marketing"), "restriction")
    return values, citations, intents, receipt["stop"]


def check(card, receipt, message, source, delta, at, tick):
    exact(card, "schema workspace case_id source edition receipt_sha256 scope draft purpose facts claims")
    require(card["schema"] == "buyer-claim-card/1" and card["purpose"] in ("marketing", "requested_quote")
            and card["scope"] == source["scope"] and type(card["facts"]) is dict and card["facts"]
            and isinstance(card["claims"], list) and 0 < len(card["claims"]) <= 256, "card")
    draft = checked_id(card["draft"])
    claims = {checked_id(k) for k in card["claims"]}
    require(len(claims) == len(card["claims"]), "duplicate_claim")
    values, citations, intents, stop = evidence(card, receipt, message, at)
    report = route(source, delta, tick)
    registered = next((x["claims"] for x in report["work"] if x["draft"] == draft), {})
    reasons = []
    if card["purpose"] == "marketing" and stop != "clear":
        reasons.append("MARKETING_RESTRICTION")
    if card["purpose"] == "requested_quote" and "quote" not in intents:
        reasons.append("NO_QUOTE_REQUEST")
    checked = {}
    for field, value in sorted(card["facts"].items()):
        require(re.fullmatch(r"[a-z][a-z0-9_]{0,30}", field) and type(value) is str, "field")
        match = field in values and value == values[field]
        checked[field] = dict(matches=match, evidence=citations.get(field))
        if not match:
            reasons.append("UNSUPPORTED_" + field.upper())
    if card["purpose"] == "requested_quote" and not {"seats", "sso"} <= card["facts"].keys():
        reasons.append("MISSING_REQUIREMENT")
    if set(registered) != claims:
        reasons.append("CLAIM_REGISTER_MISMATCH")
    editorial = {key: registered.get(key, "WITHHOLD") for key in sorted(set(registered) | claims)}
    if any(action != "RELINK" for action in editorial.values()):
        reasons.append("CHECK_PRODUCT_EVIDENCE")
    return dict(schema="buyer-claim-review/1", state="HOLD" if reasons else "REVIEW",
                case_id=card["case_id"], draft=draft, facts=checked, stop=stop, checked_at=at,
                receipt_sha256=card["receipt_sha256"], source_tick=tick, editorial=editorial,
                authority="none", external_actions=0, send=False, write=False, reasons=reasons,
                owner="sales editor", next_action="Review contact scope, the source links and the exact draft wording.")


def load(path):
    require(path.resolve() == Path(os.path.abspath(path)) and path.is_file() and
            0 < path.stat().st_size <= 262144, "local_input")
    return path.read_bytes()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("card", "receipt", "message", "editor"):
        p.add_argument(name, type=Path)
    p.add_argument("--at", required=True, help="Reply access review cut in UTC seconds")
    p.add_argument("--tick", required=True, type=int, help="Separate editorial reference clock")
    p.add_argument("--brief", action="store_true")
    args = p.parse_args()
    try:
        paths = [args.card, args.receipt, args.message, args.editor / "source.json", args.editor / "delta.json"]
        data = list(map(load, paths))
        result = check(decode(data[0]), data[1], data[2], decode(data[3]), decode(data[4]), args.at, args.tick)
        require(data == list(map(load, paths)), "input_changed")
        if args.brief:
            print(result["state"], result["draft"], "contact restriction", result["stop"])
            for field, detail in result["facts"].items():
                print(field, "verified" if detail["matches"] else "unsupported")
            for field, decision in result["editorial"].items():
                print(field, decision)
            print(", ".join(result["reasons"]) or result["next_action"])
            print("No send or write authority.")
        else:
            print(json.dumps(result, sort_keys=True))
        return 3 if result["state"] == "HOLD" else 0
    except (TypeError, ValueError, RecursionError, KeyError, OSError, AttributeError, OverflowError) as exc:
        print(json.dumps(dict(state="UNVERIFIED", reason=str(exc) if isinstance(exc, Invalid) else "check_inputs",
                              send=False, write=False, authority="none", external_actions=0)))
        return 4


if __name__ == "__main__":
    raise SystemExit(main())
