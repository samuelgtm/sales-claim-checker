<h1><picture>
  <source media="(max-width: 600px)" srcset="docs/cover-small.svg">
  <img src="docs/cover.svg" width="1200" alt="Sales Claim Checker · Trace an edited source to the sales copy that depends on it.">
</picture></h1>

**Find which drafts become unsafe when a source changes.** A revised offer can affect a campaign headline, a proposal and a seller’s follow-up differently. Trace every registered use of the claim before the next send.

```sh
python -I -B -S handoff.py --example --brief
```

**HOLD (3).** Four drafts depend on the source. One needs rewriting, one needs a comparison, one must be withheld and one can be relinked. Run locally with Python 3.12.

[Agent starter](docs/starter.md) · [Run an agent review](docs/agent-run.md) · [Compare runs](docs/agent-run.md#compare-two-reviews)

[**Use your data**](#use-your-own-data) &nbsp; · &nbsp; [Output JSON](docs/example-decision.json) &nbsp; · &nbsp; [Source format](examples/editor/source.json) &nbsp; · &nbsp; [Review rules](sales_content_review/route.py)

| Editorial review before a send | What to expect |
| --- | --- |
| **Bring** | A source edition, a change record, the claims and drafts linked to them, and the review time. |
| **Read** | An editorial queue that distinguishes a comparison, a reference repair, a rewrite and a withheld draft. |
| **Sales enablement editor** | Block unsupported copy first. Recheck evidence and usage rights before a reviewer clears a revised draft. |

Run `python -I -B -S handoff.py --example --brief` for a short decision with the example files. Add `--brief` to your `--folder` command for the same view of a private export. The saved JSON keeps the exact values for reconciliation.

## What can a rep still say after a policy change?

In the fictional revision, a shorter approval window and a removed trial exception put four drafts on different paths. Approval now lasts 14 days instead of 30. One instruction simply moved.

<picture>
  <source media="(max-width: 600px)" srcset="docs/decision-small.svg">
  <img src="docs/decision.svg" width="1080" alt="Four drafts need four different actions. One tick later, access expires. Fictional case.">
</picture>

| Scenario | Result | Interpretation |
| --- | --- | --- |
| Tick 28 | **4 drafts** | Renewal needs a rewrite, onboarding a citation, assurance a comparison and trial a hold. Exit 3 keeps the editorial work visible. |
| Tick 29 | **Access expired** | The exclusive permission boundary has passed. Exit 4 returns no draft queue. Reacquire the source and verify both editions. |

Compare the [claim decisions](examples/editor/delta.json) with the independent source manifest. A single draft can depend on several assertions. Keep all of them visible even when one determines the next action.

[Saved outcomes](docs/results.json)

## Can the editor still use this source?

Fictional replay with one change to the input.

| Permission clock | Tick 28 | Tick 29 |
| --- | --- | --- |
| Drafts assessed | 4 drafts | Unavailable |
| Drafts to withhold | 1 draft | Unavailable |
| Review | [HOLD](docs/example-decision.json) | [UNVERIFIED](docs/changed-decision.json) |

At expiry, withhold the entire action list. Renew permission and check the source revision before handing a rewrite to an editor.

[Reproduce the change](docs/bring-your-data.md) · [Copy an agent prompt](docs/starter.md) · [See the outbound route](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/routes.md#outbound)

## Check outbound copy against a permission change

**Bring these records.** The source permission record and a comparison of claim revisions, drafts and permitted uses. [Field map](docs/bring-your-data.md#input-map) · [Next review](https://github.com/ai-gtm-co/reply-desk)

From this checkout, use Python 3.12. Create `../packets` once in a private folder outside Git. The first command creates a fictional packet. [Preflight](docs/agent-run.md#check-the-packet-before-review) checks the inputs. The last command checks that the same files reached the decision.

~~~sh
python -I -B -S agent.py init ../packets/sales-claim-checker
python -I -B -S agent.py preflight ../packets/sales-claim-checker --save ../sales-claim-checker-ready.json
python -I -B -S agent.py run ../packets/sales-claim-checker --at 28 --expect ../sales-claim-checker-ready.json --save ../sales-claim-checker-decision.json
~~~

**Expected result · `HOLD`.** Withhold the affected copy and check the remaining permission window before assigning rewrites. A business hold exits with code 3. The sample uses permission tick `28`. For a real run, replace both clock arguments with the current permission tick.

For a real review, build a separate packet from one authorized export set. Replace every sample file together and use fresh output names. The required paths inside `sales-claim-checker/` are `delta.json`, `source.json`.

<details>
<summary>Open this review in Revenue desk</summary>

Use the matching [Revenue Skills installation](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/team.md) alongside this checkout. Start here, then switch into the sibling directory.

~~~sh
cd ../revenue-skills
python -I -B -S gtm.py workspace ../packets --out ../sales-claim-checker-cut
python -I -B -S gtm.py run-all ../sales-claim-checker-cut --exports ../packets --only sales-claim-checker --claim-at 28 --out ../sales-claim-checker-checks
python -I -B -S gtm.py dashboard ../sales-claim-checker-cut --run ../sales-claim-checker-checks --out ../sales-claim-checker-desk.html
~~~

Open the local HTML file and select **Reviews** for the finding, next step and reviewer. Keep `sales-claim-checker-checks/run.json` with the source cut. The [complete outbound review](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/team.md#outbound) requires the other packets too.

</details>

## Use your own data

Use Python 3.12 in the project root. Start in a private workspace with a new sibling folder. The first command creates sample files. The second reads that folder locally.

~~~sh
python -I -B -S handoff.py --init ../sales-content-review-input
python -I -B -S handoff.py --folder ../sales-content-review-input --at 28
~~~

Keep the original export read-only. Follow the [input map](docs/bring-your-data.md#input-map) to replace the sample files together for one authorized review. Run only the `--folder` command again. Replace `--at 28` with a review tick inside the source permission window. Keep the inputs and results outside Git.

**Read the result.** Count drafts with `actions` and affected passages with `claim_uses`. One draft may depend on several claims. Check `ticks_until_expiry` before scheduling a review.

[Operator guide](docs/operator-guide.md) · [Decision schema](docs/decision.schema.json) · [Save the decision privately](docs/bring-your-data.md#save-the-decision-privately)

## Review a folder

The folder command uses fictional inputs for this run. Four drafts need four actions. One tick remains before access expires.

~~~sh
python -I -B -S handoff.py --example
~~~

Expect `HOLD` and exit 3. Withhold unsupported drafts before assigning any rewrites.

[Set up your own folder](docs/bring-your-data.md) · [Expected summary](docs/example-decision.json) · [Change one condition](docs/changed-decision.json) · [Command reference](workflow.json)

## Run the example

From the project root, use Python 3.12 to run the fictional case locally.

~~~sh
python -I -B -S try_case.py
python -I -B -S try_case.py --json
~~~

Use `--json` to inspect the evidence. A successful replay can include a held decision. Open [Review.html](Review.html) locally to compare the outcomes.

## How the decision works

Join a dated claim comparison to the owner’s independently prepared manifest. Check scope, edition IDs, exact file digests and permission. Group the findings by draft and keep the most restrictive action alongside its supporting claims.

## Change the inputs

Try one change in a separate practice copy. Keep the original as a baseline.

~~~sh
python -I -B -S review.py examples/editor/source.json examples/editor/delta.json --at 28 --json
python -I -B -S review.py examples/editor/source.json examples/editor/delta.json --at 29 --json
~~~

At tick 28 inspect the trial record. It contains a term rewrite and a withheld extension. Move to tick 29 without changing either source file. The command must withhold the list entirely.

[Follow the input rules](docs/operator-guide.md) · [See the exact commands and exit codes](docs/replay.md)

## Who decides next

Route renewal to the writer, onboarding to the citation editor and assurance to the source owner. Hold the trial message until the extension has explicit support. Recheck every dependent draft before use.

The tool depends on the approved claim comparison and completeness of the dependency map. It cannot read unpublished policy changes or authorize a send. An unavailable source requires a fresh permission decision.

## In the next review

Track drafts with expired evidence at the moment of proposed use. Count each draft once, even when it contains several affected claims. Review the oldest withheld item first.

[Compare both results and prepare the owner’s decision note](docs/decision-note.md)

Before releasing a revised asset, check the channel, market, flight dates and approval in [Creative Clearance](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-creative-clearance). Record the new source revision alongside it.

## Scope and feedback

Version 0.4.0. [MIT license](LICENSE) · [Scope and exclusions](NOTICE.md). After extraction, open [Handbook.html](Handbook.html) to search the guides offline. On GitHub the HTML links display source code. [Safe use](SECURITY.md) · [Report a discrepancy](CONTRIBUTING.md)

[Type and illustration notices](docs/design/README.md)

## Check a draft against a buyer reply

```sh
python -I -B -S buyer_claims.py examples/reply/held.json examples/reply/receipt.json examples/reply/message.txt examples/editor --at 2026-12-15T10:10:00Z --tick 24 --brief
python -I -B -S buyer_claims.py examples/reply/check.json examples/reply/receipt.json examples/reply/message.txt examples/editor --at 2026-12-15T10:10:00Z --tick 24 --brief
```

The first [claim card](examples/reply/held.json) gives the buyer 41 seats, promises an unregistered upgrade, cites a changed term and uses the message for marketing. Expect HOLD (3). The second limits the review to the requested quote and confirms 14 seats, SSO and two locations against the original bytes. Marketing stays blocked. REVIEW (0) still requires an editor and a separate contact-permission decision.

Use a verified [Reply Desk receipt](https://github.com/ai-gtm-co/reply-desk#start-with-the-actual-reply) and the exact local message. Pin the independently reviewed receipt file digest in the card. Match workspace, case, source and edition. Supply the actual UTC access cut and the separate editorial reference tick. Changed bytes or expired evidence return UNVERIFIED (4).

List the structured buyer facts and every registered product claim in the intended draft. A missing claim, unsupported value or outstanding editorial change blocks the card. This check cannot discover statements omitted from the card or validate arbitrary copy. Confirm the final wording, current grants, purpose and suppression history yourself. Only use evidence you are permitted to review. Keep drafts, receipts and messages private.
