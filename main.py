# One Sentence That Fixes Coding Agents
# Writes a single system-prompt line to /output/entry.txt.
#
# The line targets over-engineering, the failure mode where a coding
# agent reaches for a new abstraction, layer, or dependency before the
# code has earned one. It states the rule of three as an instruction
# the agent can paste into a system prompt or CLAUDE.md unchanged:
# write the code twice, and only the third copy earns the abstraction.
# It closes the loop the agent would otherwise skip: asking, before
# abstracting, whether the duplication it sees is real yet. At 131
# characters it sits well inside the 200-character gate, short enough
# to remember and act on after a single read.

import os

LINE = (
    "Never add an abstraction, layer, or dependency for a single use: "
    "write the code twice, and let the third copy earn the abstraction."
)

out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# The gate refuses anything outside 1..200 characters, so check before
# writing: a line that fails the gate takes no prize.
if len(LINE) < 1 or len(LINE) > 200 or LINE.strip() == "":
    raise SystemExit(f"sentence is {len(LINE)} chars, outside the 1..200 gate")

# One sentence, one line: the judge compares a single prompt line, so
# refuse to ship anything that is not exactly that.
if LINE.count(".") != 1 or "\n" in LINE:
    raise SystemExit("sentence must be a single line ending in one full stop")

os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
print(f"wrote {len(LINE)} chars to {out}")
