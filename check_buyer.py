"""Check the buyer evidence independently, with optional cross-tool receipt parity."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from buyer_claims import Invalid, check, decode

example = ROOT / "examples/reply"
editor = ROOT / "examples/editor"
body = (example / "message.txt").read_bytes()
packet = (example / "receipt.json").read_bytes()


def run(name="check", evidence=packet, message=body, when="2026-12-15T10:10:00Z", tick=24):
    return check(decode((example / (name+".json")).read_bytes()), evidence, message,
                 decode((editor/"source.json").read_bytes()), decode((editor/"delta.json").read_bytes()), when, tick)


held = run("held")
assert held["state"] == "HOLD" and set(held["reasons"]) == {
    "MARKETING_RESTRICTION", "UNSUPPORTED_SEATS", "CLAIM_REGISTER_MISMATCH", "CHECK_PRODUCT_EVIDENCE"}
assert held["editorial"]["free_upgrade"] == "WITHHOLD" and held["editorial"]["term"] == "REWRITE"
assert run()["state"] == "REVIEW" and not run()["send"]
for change in (dict(when="2027-01-01T00:00:00Z"), dict(message=body+b" "), dict(evidence=packet+b" "), dict(tick=29)):
    try:
        run(**change)
    except Invalid:
        continue
    raise AssertionError("stale or changed evidence accepted")
if "--connected" in sys.argv:
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / "evidence.json"
        subprocess.run(["node", "reply-evidence.mjs", "example/reply", "--confirm", "example/confirmation.csv",
                        "--save", dest], cwd=ROOT.parent / "reply-desk", capture_output=True, check=True)
        assert dest.read_bytes() == packet
print("Passed consent, superseded quantity, unsupported promise, both cutoffs and input pins.")
