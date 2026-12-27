# Withdraw a claim when its source changes

[The memo builder](../pilot_memo.py) is the reporting step in Revenue Skills' offline pilot review. Its inputs come from the trusted runner in memory. Run the [standalone checks](../check_pilot_memo.py) from Sales Claim Checker with Python 3.12.

~~~powershell
python -I -B -S check_pilot_memo.py
~~~

In a trusted grouped tree, run the integrated example from the common parent.

~~~powershell
$r = python -I -B -S ai-gtm-co/revenue-skills/pilot.py --tools-dir . | ConvertFrom-Json
$r.sources
$r.memos.dispatch.claims | ConvertTo-Json -Depth 6
$r.memos.dispatch.controls | Format-Table
$r.memos.dispatch.pilot
~~~

Each source carries its logical path, expected SHA-256, actual SHA-256 and status. The runner reads the reviewed bytes once. A missing file produces MISSING. Any byte change produces CHANGED. Follow each claim's refs to that register. A flagged claim loses its value. Recheck the original edition independently before using it again. Matching digests cannot establish the truth of a source or permission to use it.

| Claim | Basis | On withdrawal |
| --- | --- | --- |
| OBSERVED_FIXTURE | The process source and locator | Withhold that count and hold the process |
| SIMULATED | Cost assumptions, selected option and fictional discovery volume | Withhold projections for every affected option |
| ADVISORY | Both source checks plus discovery gates and the chosen option | Withhold the disposition and pause the pilot |
| UNKNOWN | Adoption, actual expenses and live permission | Leave unknown pending independent evidence |

The memo preserves independent claims so a reviewer can distinguish an unsupported conclusion from an unaffected calculation. A paused plan is a contingency only. SHADOW_REVIEW proposes a comparison under human control. Every deployment remains blocked. The matrix names the role, check, record and failure response. The manual process stays authoritative through all three milestones.

If a source disappears, stop the affected review, keep the original decision log and route outstanding cases to the named human fallback. For a changed edition, reconcile each difference, repeat readiness and costing, issue a fresh review packet and collect new judgments. Never replace a trusted reference simply to make a failed check pass.
