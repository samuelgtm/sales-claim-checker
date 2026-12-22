# Bring your own data

[Overview](../README.md) · [Operator guide](operator-guide.md) · [Workflow contract](../workflow.json) · [Decision schema](decision.schema.json)

**Sales enablement editor** · Route drafts to editors when buyer-facing claims change or lose support.

[Map the files](#input-map) · [Read the decision](#what-to-take-to-the-meeting) · [Run the supplied case](#reproduce-the-supplied-decision)

## Set up a separate folder

Use Python 3.12 from the root of a complete copy. The commands use the standard library. No service or package installation is required.

Run both lines once unchanged to practice. The first creates a new sibling folder containing fictional inputs. The second reads that folder and returns the same decision in supplied mode. A copied example is still fictional.

~~~sh
python -I -B -S handoff.py --init ../sales-content-review-input
python -I -B -S handoff.py --folder ../sales-content-review-input --at 28
~~~

Work in an approved private location. Keep originals read-only. Collect one complete, authorized cut and replace the examples together. Use opaque IDs wherever the contract permits. Keep credentials and unrelated records out.

## Input map

| File relative to the new folder | Example in this project |
| --- | --- |
| `source.json` | [examples/editor/source.json](../examples/editor/source.json) |
| `delta.json` | [examples/editor/delta.json](../examples/editor/delta.json) |

Place the independent source owner file beside the permitted comparison. The clock must still be inside both permissions. Draft actions count each draft once. Claim uses can exceed that count because a draft can cite several claims.

- `--at` — Review tick in the permission window.

Replace every example control when reviewing another period. No control defaults apply to a supplied folder.

**Change one thing in a practice copy.** Run the same folder at tick 29. Expired permission must withhold the summary, including the list of draft actions.

[See the changed decision](changed-decision.json) · Expected state `UNVERIFIED`.

## What to take to the meeting

**Sales enablement editor** — Count drafts with `actions` and affected passages with `claim_uses`. One draft may depend on several claims. Check `ticks_until_expiry` before scheduling a review.

Withhold unsupported copy and identify drafts whose permission will expire before review.

| What the command checks | What the owner still needs to establish |
| --- | --- |
| Source permission at review time | Unlisted drafts or claims |
| Local comparison edition and scope | Legal or editorial approval |
| Draft-level and claim-level actions | Publication |

Read the two columns independently. They list the scope of the review and the questions outside it.

## Save the decision privately

Append `--save` and a new path outside the project to an example or folder run. For a separate receipt from the practice folder, run the line below.

~~~sh
python -I -B -S handoff.py --folder ../sales-content-review-input --at 28 --save ../sales-content-review-decision.json
~~~

The result contains a state, an owner, the scope of the check and the next action. Completed checks also include facts and a fingerprint of the input bytes, controls, workflow and edition. A match supports repeatability. It cannot authenticate the person or system that supplied the files.

| Exit | Meaning | Owner action |
| --- | --- |
| 0 | REVIEW or successful setup | Read the evidence before approving any change. |
| 3 | HOLD | Keep the restriction in force. Follow the next action. |
| 4 | UNVERIFIED | Reacquire missing, changed or out-of-scope evidence. |
| 2 | INVALID or command error | Check the parameters, formats and output path. Ignore any incomplete output. |

Reacquire authorized source records and the matching comparison. Never extend an expiry manually.

A completed replay and a decision answer different questions. The replay can pass while the decision is HOLD. Missing evidence can also cause a parser to reject a file. Treat every nonzero status as a stop.

## Reproduce the supplied decision

~~~sh
python -I -B -S handoff.py --describe
python -I -B -S handoff.py --example
~~~

**HOLD** · Four drafts need four actions. One tick remains before access expires.

Withhold the unsupported draft first. Two drafts use multiple claims. Count one priority per draft even when several claims changed.

[Inspect the fictional decision](example-decision.json). Withhold unsupported drafts before assigning any rewrites.

## Local operating limits

- Only the named files are read from the input folder. Extra files are ignored. Use regular local files, up to 8 MiB each and 32 MiB combined. Individual engines can impose tighter limits.
- Review runs use a temporary local copy and reread the named inputs before returning facts. Use an approved temporary directory. An interrupted run can leave temporary files.
- Keep amounts in the reported currency and unit. Never add overlapping exposure across reports. A missing value is unknown.
- Keep the receipt private. It can expose commercial values even without raw rows. Recheck source freshness, permissions and earlier decisions before taking action. No command here sends, writes back to a provider or grants approval.

[Privacy and reporting](../SECURITY.md) · [Type and illustration notices](design/README.md)
