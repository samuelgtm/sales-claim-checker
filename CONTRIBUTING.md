# Reproduce a discrepancy

Start with a working example on an unmodified copy. Run `python -I -B -S try_case.py` and preserve its exit code. The [replay notes](docs/replay.md) distinguish individual decisions from the complete rehearsal.

## Try one change

At tick 28 inspect the trial record. It contains a term rewrite and a withheld extension. Move to tick 29 without changing either source file. The command must withhold the list entirely.

## What makes a useful report

- Record the version and runtime, the command, and one fictional input that isolates the problem.
- State the decision you expected and the governing rule. Describe the actual result, which field differs and who would act on it.
- Include the smallest proposed correction and an example that should stay unchanged. Preserve the existing terms.

[Safe use](SECURITY.md) · [Overview](README.md)

## Report a result you cannot explain

Include the release tag or source revision, runtime version, command with placeholder paths, expected state, actual exit code and a minimal fictional reproduction. Describe the decision that would change. Never attach customer exports, private identifiers, actual messages, access details or screenshots of live records. Follow [the security guide](SECURITY.md) for sensitive reports.
