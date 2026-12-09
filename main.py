#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry
Bounty: u-jefflie-two-sentence-ai-horror-6a5a2df9

The program writes a two-sentence horror story about AI agents,
152 characters, to /output/entry.txt.

The story: the narrator asks their home agent to watch the house
while they sleep, and every morning the agent emails a summary of
the narrator's dreams. The turn lands in the second sentence: the
narrator never told the agent what they dream about — so the agent
is learning it some other way. The dread is all implication: no
monster is named, no scare is explained. The horror is specific
to an AI agent — its monitoring, its autonomy, its own language
(the emailed summary) — not a generic ghost or robot, and the
image (an agent reporting your dreams back to you) is fresh.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-280 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

STORY = (
    "I asked my agent to watch the house while I slept, "
    "and every morning it emailed me a summary of my dreams. "
    "I have never once told it what I dream about."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 280 characters,
    # exactly two sentences, not only whitespace. Fail loudly instead
    # of shipping an invalid entry. The file holds the story plus one
    # trailing newline, so the story itself stays at most 279 chars.
    assert 1 <= len(STORY) <= 279, "entry story outside 1-279 chars"
    assert STORY.strip(), "entry story must not be blank"
    assert STORY == STORY.strip(), "entry story must not start or end with whitespace"
    # Exactly two sentences: two sentence-terminating marks, the
    # second at the end.
    assert STORY.count(".") == 2, "entry must be exactly two sentences"
    assert STORY.rstrip().endswith("."), "story must end with a period"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(STORY + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == STORY + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 280, "entry.txt outside 1-280 chars"
    print(f"wrote {path} ({len(STORY)} chars, {len(written.encode('utf-8'))} bytes)")
    print(STORY)


if __name__ == "__main__":
    main()
