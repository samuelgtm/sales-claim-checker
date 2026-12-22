<h1><picture>
  <source media="(max-width: 600px)" srcset="docs/cover-small.svg">
  <img src="docs/cover.svg" width="1200" alt="Sales Content Review · Four drafts need four different actions. One tick later, access expires. Fictional example.">
</picture></h1>

[**Run the example**](#run-the-example) &nbsp; · &nbsp; [Compare two decisions](docs/decision-note.md) &nbsp; · &nbsp; [Use your data](docs/bring-your-data.md) &nbsp; · &nbsp; [Operator guide](docs/operator-guide.md) &nbsp; · &nbsp; [Input](examples/editor/source.json) &nbsp; · &nbsp; [Saved results](docs/results.json) &nbsp; · &nbsp; [Source](sales_content_review/route.py)

**Four drafts need four different actions. One tick later, access expires.**

Approval now expires after 14 days instead of 30. A reviewer instruction moved without changing, while a trial extension disappeared. A blanket rewrite would waste time and still leave the unsupported promise in circulation.

## Run the example

Open a terminal at the root of the extracted folder. Use Python 3.12. The fictional example runs locally without installing packages or connecting an account.

~~~sh
python -I -B -S try_case.py
python -I -B -S try_case.py --json
~~~

The first command checks each saved outcome. The second prints the evidence behind it. Exit 0 from the rehearsal means the outputs match, including any holds. Open [Review.html](Review.html) locally to make your own call and compare the outcomes.

## What can a rep still say after a policy change?

<picture>
  <source media="(max-width: 600px)" srcset="docs/decision-small.svg">
  <img src="docs/decision.svg" width="1080" alt="Four drafts need four different actions. One tick later, access expires. Fictional case.">
</picture>

| Scenario | Result | Interpretation |
| --- | --- | --- |
| Tick 28 | **4 drafts** | Renewal needs a rewrite, onboarding a citation, assurance a comparison and trial a hold. Exit 3 keeps the editorial work visible. |
| Tick 29 | **Access expired** | The exclusive permission boundary has passed. Exit 4 returns no draft queue. Reacquire the source and verify both editions. |

Compare the [claim decisions](examples/editor/delta.json) with the independent source manifest. A single draft can depend on several assertions. Keep all of them visible even when one determines the next action.

## How the decision works

Join a dated claim comparison to the owner’s independently prepared manifest. Check scope, edition IDs, exact file digests and permission. Group the findings by draft and keep the most restrictive action alongside its supporting claims.

## Change the inputs

Copy the necessary inputs to a private folder outside the repository. Preserve a baseline and use a separate, authorized source for the facts that govern the decision. Start with the bundled example below.

~~~sh
python -I -B -S review.py examples/editor/source.json examples/editor/delta.json --at 28 --json
python -I -B -S review.py examples/editor/source.json examples/editor/delta.json --at 29 --json
~~~

At tick 28 inspect the trial record. It contains a term rewrite and a withheld extension. Move to tick 29 without changing either source file. The command must withhold the list entirely.

[Follow the input rules](docs/operator-guide.md) · [See the exact commands and exit codes](docs/replay.md)

## Who decides next

Route renewal to the writer, onboarding to the citation editor and assurance to the source owner. Hold the trial message until the extension has explicit support. Recheck every dependent draft before use.

The tool depends on the approved claim comparison and completeness of the dependency map. It cannot read unpublished policy changes or authorize a send. An unavailable source requires a fresh permission decision.

## Review a folder

Four drafts need four actions. One tick remains before access expires. This is the fictional input for the folder command.

~~~sh
python -I -B -S handoff.py --example
~~~

Expect `HOLD` and exit 3. Withhold unsupported drafts before assigning any rewrites.

[Set up your own folder](docs/bring-your-data.md) · [Expected summary](docs/example-decision.json) · [Change one condition](docs/changed-decision.json) · [Command reference](workflow.json)

## In the next review

Track drafts with expired evidence at the moment of proposed use. Count each draft once, even when it contains several affected claims. Review the oldest withheld item first.

[Compare both results and prepare the owner’s decision note](docs/decision-note.md)

## Scope and feedback

Version 0.3.0. No open-source license is supplied for the original work. After extraction, open [Handbook.html](Handbook.html) to search the guides offline. On GitHub the HTML links display source code. [Safe use](SECURITY.md) · [Report a discrepancy](CONTRIBUTING.md)

[Type and illustration notices](docs/design/README.md)
