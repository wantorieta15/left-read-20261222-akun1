#!/usr/bin/env python3
"""Left on Read, One Sentence — Make Fun bounty entry generator.

Winner formula applied here:
- An exact clock time (2:07 PM) makes the scene feel witnessed, not invented.
- Quoted dialogue ('we need to talk') gives the reader a voice to hear.
- A counted escalation (14 drafted replies, then reply 14) turns silence
  into a visible, worsening process instead of a flat excuse.
- The final punch word lands last: needing a lawyer reframes a small
  social delay as legal panic, so the sentence ends on its funniest beat.
- Zero em-dashes and no stock sleep/wifi excuses; the comedy comes from
  overthinking, which is exactly what being left on read feels like.

The gate for this bounty is one UTF-8 sentence of 1-240 characters in
entry.txt. This script asserts those constraints before writing.
"""

import os

ENTRY = (
    "I left you on read because you sent 'we need to talk' at 2:07 PM, "
    "I drafted 14 replies, and by reply 14 I had talked myself into "
    "needing a lawyer."
)


def main() -> None:
    # Gate checks: length, single line, exactly one sentence.
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of 1-240"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    assert "—" not in ENTRY, "no em-dashes allowed in this entry"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (never via a temp file + rename) and chmod 644 so the
    # grader, running as a different uid, can read the result.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
