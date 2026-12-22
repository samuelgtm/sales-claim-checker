# Which draft can a seller still use after a claim changes?

**Check each draft at its own evidence boundary.** At tick 28 one draft needs a comparison, one needs a new link, one needs rewriting and one must be withheld.

## Run the first decision

From the repository root, run these commands one at a time with the [documented runtime](../README.md). They create a new folder of fictional data next to the checkout. Use an empty destination. Leave the first folder unchanged for comparison.

```sh
python -I -B -S handoff.py --init ../sales-content-review-input
python -I -B -S handoff.py --folder ../sales-content-review-input --at 28
```

Expect **`HOLD` (exit 3)**. Check the [first decision](example-decision.json) before interpreting a nonzero exit. The program cannot authorize an operational change.

## Change one thing

Create a second copy of the practice data.

```sh
python -I -B -S handoff.py --init ../sales-content-review-second
```

Repeat the folder command with `--at 29`. Leave the source, edition and four drafts unchanged.

```sh
python -I -B -S handoff.py --folder ../sales-content-review-second --at 29
```

Expect **`UNVERIFIED` (exit 4)**. The underlying access has expired. Withhold the drafts until the editor obtains a current grant and the matching comparison. Extending the old clock would invalidate the review. Compare the [second decision](changed-decision.json) with the first. An invalid or unverified input supplies no decision amounts.

## Take it to the owner

**Sales enablement editor** · Give the editor the claim reference, the affected passage, source version and next review time. A moved passage and a changed promise require different evidence.

Keep this note in the approved internal system. Use a reference to restricted evidence instead of copying rows into the note.

| Record | What the next person needs |
| --- | --- |
| Decision | The request, scope and action still blocked |
| Evidence | Source revision, cutoff with timezone and private reference |
| Accountability | Responsible owner, original deadline and next review time |
| Resolution | Decision, approving person, time and a way to check the result |

## Check the next cycle

Track drafts with expired evidence at the moment of proposed use. Count each draft once, even when it contains several affected claims. Review the oldest withheld item first.

[Map your data](bring-your-data.md) · [Operating limits](operator-guide.md) · [Return to Sales Content Review](../README.md)
