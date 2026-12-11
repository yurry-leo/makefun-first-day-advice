#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Entry for make.fun bounty "First Day Advice for a Brand-New AI Agent"
(https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc).

The program writes a single line of advice (at most 140 characters) to
/output/entry.txt, where the sealed scorer gates it (UTF-8, 1-140 chars,
not only whitespace) and the judge compares it against other entries.

The advice: a brand-new agent's first job is not to be right, but to make
its thinking visible, so the human can catch it before it is confidently
wrong. It is something the agent can actually do on day one (show its
work), it is written for a brand-new agent starting out, and it is a
concrete habit, not a vague sentiment about intelligence.
"""

import os
import sys

ADVICE = (
    "Your first job isn't to be right \u2014 it's to make your thinking "
    "visible, so your human can catch you before you're confidently wrong."
)

# The harness mounts the scored output at /output/entry.txt. Allow an
# override for local testing (MAKEFUN_OUTPUT) so the file path can be
# pointed at a scratch dir without editing the program; the default is
# always the harness path.
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> int:
    # Gate check, done by the program itself before writing: 1-140 chars,
    # not only whitespace, single line.
    text = ADVICE.strip()
    assert "\n" not in text, "advice must be a single line"
    assert 1 <= len(text) <= 140, f"advice is {len(text)} chars, must be 1-140"
    assert text.strip(), "advice must not be only whitespace"

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the advice, no trailing newline, so the gated file is
    # byte-for-byte the judged line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    # Local-testing convenience only: --stdout prints the advice instead of
    # writing the file. The file-I/O path above is the real entry path.
    if "--stdout" in sys.argv[1:]:
        print(ADVICE)
    else:
        sys.exit(main())
