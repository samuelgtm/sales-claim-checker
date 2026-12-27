"""Build an advisory memo from reviewed fictional sources and a selected option."""
from hashlib import sha256

DESIGNS = {
    "eliminate": "Omit the step in a copy. Check downstream obligations with the manual owner.",
    "simplify": "Remove a handoff in a copy and compare exceptions with the full checklist.",
    "standardize": "Apply one checklist to the sample and record every necessary deviation.",
    "assist": "Show a draft with its supporting record. A human makes every decision.",
    "automate": "Replay the rule in isolation. Compare every proposed action with a human decision.",
    "defer": "Keep the existing procedure. Revisit after new evidence or a change in constraints."
}


def inspect(path, expected, raw):
    actual = sha256(raw).hexdigest() if raw is not None else None
    status = "MISSING" if actual is None else "MATCH" if actual == expected else "CHANGED"
    return dict(path=path, expected_sha256=expected, actual_sha256=actual, status=status)


def claim(kind, value, sources, *refs):
    issues = {key: sources[key]["status"] for key in refs if sources[key]["status"] != "MATCH"}
    return dict(kind=kind, refs=list(refs), flags=issues, value=None if issues else value)


def memo(process, discovery, sources, observation, scenarios, readiness, choice):
    """No source substitutions. Only the linked claims lose support."""
    observed = claim("OBSERVED_FIXTURE", observation, sources, process)
    projected = claim("SIMULATED", scenarios, sources, "assumptions")
    projected.update(option=choice, volume=discovery["volume"])
    blockers = [name for name, gate in readiness.items() if not gate["score"]]
    if observed["flags"] or projected["flags"]:
        blockers.append("evidence")
    if choice == "defer":
        blockers.append("deferred")
    elif projected["value"] is not None:
        blockers.extend(name for name in ("central", "conservative")
                        if scenarios[name]["signal"] != "REVIEW")
    state = "HOLD" if blockers else "SHADOW_REVIEW"
    decision = claim("ADVISORY", state, sources, process, "assumptions")
    owner = discovery.get("owner") or None
    fallback = discovery["human_fallback"]
    controls = [
        dict(owner="data-steward", check="Confirm current scope and rights before each cut.",
             proof="Scoped grant and expiry", failure="Deny access and quarantine the cut."),
        dict(owner="controller", check="Match source digests and reconcile every case ID.",
             proof="Cut manifest and exception register", failure="Hold affected claims and replay."),
        dict(owner=owner or "unassigned", check="Verify every output against the manual decision before use.",
             proof="Paired decisions and overrides", failure=fallback),
        dict(owner="pilot-lead", check="Review adoption, errors, cash and reviewer minutes weekly.",
             proof="Eligible case log and cost ledger", failure="Stop the shadow run and restore the manual queue.")
    ]
    return dict(process=process, owner=owner, choice=choice, design=DESIGNS[choice],
                state=state, blockers=blockers,
                rationale=("Resolve the listed blockers before reconsidering the choice." if blockers else
                           "All gates pass in the fixture. Central and conservative estimates support a shadow test only."),
                claims=dict(observation=observed, economics=projected, disposition=decision,
                            unknown=dict(kind="UNKNOWN", value=None,
                                         questions=["Actual adoption", "Real error costs", "Live permissions"])),
                readiness=readiness, controls=controls, human_fallback=fallback,
                pilot=dict(status="PAUSED" if blockers else "PROPOSED",
                           day_30="Resolve all holds. Reconcile the manual baseline and rehearse restore.",
                           day_60="Pair every shadow case with a human decision. Log skips and overrides.",
                           day_90="Reconcile costs and capacity. Review adoption and every discrepancy before any expansion.",
                           adoption="At least 16 of the first 20 consecutive eligible cases complete paired review "
                                    "by day 90. Count skips as failures. Fewer than 20 is inconclusive.",
                           stop="Stop on lost rights or ownership, evidence drift, any unsafe output, more errors "
                                "than manual, review minutes over budget, nonpositive revised central or conservative "
                                "net cash, or failed or inconclusive adoption.",
                           rollback="Disable the trial, discard queued suggestions and restore the saved manual "
                                    "checklist. Reconcile open IDs and obtain controller sign-off before a retest."),
                deployment="BLOCKED", authority="none", external_actions=0)
