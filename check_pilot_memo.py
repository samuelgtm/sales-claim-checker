"""Exercise independent withdrawal, joint withdrawal and control holds."""
from hashlib import sha256
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pilot_memo import inspect, memo


def sample(observation=b"cut", assumptions=b"book", ready=True, signal="REVIEW", choice="assist"):
    sources = {key: inspect(key, sha256(original).hexdigest(), value)
               for key, original, value in [("task", b"cut", observation), ("assumptions", b"book", assumptions)]}
    scenarios = dict(central=dict(signal="REVIEW"), conservative=dict(signal=signal),
                     adverse=dict(signal="NO_INVESTMENT"))
    return memo("task", dict(owner="lead", volume=25, human_fallback="Manual check"), sources, dict(total=5),
                scenarios, dict(access=dict(score=int(ready))), choice)


class Memo(unittest.TestCase):
    def test_dependency(self):
        for raw, issue in ((None, "MISSING"), (b"edited", "CHANGED")):
            for source, field, other in (("task", "observation", "economics"),
                                         ("assumptions", "economics", "observation")):
                result = sample(observation=raw) if source == "task" else sample(assumptions=raw)
                self.assertEqual(result["state"], "HOLD")
                claims = result["claims"]
                for name in (field, "disposition"):
                    self.assertEqual(claims[name]["flags"], {source: issue})
                    self.assertIsNone(claims[name]["value"])
                self.assertEqual(claims[other], sample()["claims"][other])
        self.assertEqual(sample(None, b"")["claims"]["disposition"]["flags"],
                         {"task": "MISSING", "assumptions": "CHANGED"})

    def test_advisory(self):
        good = sample()
        self.assertEqual(good["state"], "SHADOW_REVIEW")
        self.assertEqual(good["deployment"], "BLOCKED")
        self.assertEqual(good["authority"], "none")
        self.assertEqual(good["external_actions"], 0)
        self.assertTrue(all(c["owner"] and c["check"] and c["proof"] and c["failure"] for c in good["controls"]))
        self.assertEqual(good["human_fallback"], "Manual check")
        self.assertTrue(all(good["pilot"][k] for k in ("day_30", "day_60", "day_90", "adoption", "stop", "rollback")))
        for held in (sample(ready=False), sample(signal="NO_INVESTMENT"), sample(choice="defer")):
            self.assertEqual(held["pilot"]["status"], "PAUSED")


if __name__ == "__main__":
    unittest.main()
