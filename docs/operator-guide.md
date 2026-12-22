# Decide which sales drafts can still use a claim

The source owner maintains permission and timing. An editor maintains a map from stable claim IDs to drafts. The reviewer of the two source editions supplies a separate claim comparison.

```sh
python -I -B -S review.py examples/editor/source.json examples/editor/delta.json --at 28
python -I -B -S review.py examples/editor/source.json examples/editor/delta.json --at 29
```

At tick 28 the renewal needs a rewrite, onboarding needs a new citation, assurance needs comparison and the trial claim must be withheld. The first command exits 3 with an editorial queue. At tick 29 access expires. The second exits 4 and withholds the list. Obtain a newly permitted edition instead of advancing the expiry by hand.

## Replace the example

1. Use a permitted offline `claim-delta/1` from Claim Diff or reproduce the [same contract](../examples/editor/delta.json). Check the earlier and later edition IDs, exact file hashes, scope, source, checking time and expiry. Keep all passages in the restricted editorial workspace.
2. Have the source owner supply [an independent manifest](../examples/editor/source.json). The source must still be permitted and `OBSERVED`. Use one monotonic clock with `observed ≤ retrieved ≤ checked ≤ at`. The review must precede both exclusive expiries. Any withdrawal supersedes an earlier allowance.
3. Bind the manifest to the exact comparison the owner reviewed. The following prints the digest for a trusted generated comparison. The owner must verify the contents before accepting that digest.

```python
from hashlib import sha256
import json
from pathlib import Path

delta = json.loads(Path("examples/editor/delta.json").read_bytes())
encoded = json.dumps(delta, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
print(sha256(encoded.encode("utf-8")).hexdigest())
```

4. Fill `drafts` with opaque draft IDs and every claim each uses. Never omit the weaker claims from the review. One missing passage can block a draft even when its other claim merely needs a rewrite.
5. Replace both paths and the review time. Review each line with the editor. `WITHHOLD` removes the unsupported claim from use, `COMPARE` needs judgment, `REWRITE` needs new wording and `RELINK` needs a current citation. An editor must check the final wording and permission again.

This route cannot verify the truth of a human judgment, discover unknown drafts, fetch a source or distribute copy. Keep the inventory, access decision and evidence under the source owner's controls.
