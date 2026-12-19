"""Writes the JSON cleanup program (Node.js 22) to /output/entry.txt.

The judged text is the JavaScript source below, 1-1000 characters.
It was checked locally against hand cases and randomized inputs:
first record per id wins, numeric sort, every field preserved.
"""

import os
from pathlib import Path

PROGRAM = """\
const fs = require("node:fs");

// Read the whole input once. It is always a valid JSON array.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass, first record per id wins: a later duplicate, whatever
// data it carries, never replaces the record already stored.
// Map keys compare numbers by value, so -0 and 0 are one id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric order, negatives included. Comparing with > and <
// instead of subtracting keeps large safe-integer ids exact.
// The stored objects are untouched, so every field survives.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = Path(env_dir) if env_dir else Path("/output")
    if env_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
    elif not out_dir.is_dir():
        out_dir = Path(".")
    target = out_dir / "entry.txt"
    target.write_text(PROGRAM, encoding="utf-8")
    print(PROGRAM)
    print(f"({len(PROGRAM)} chars -> {target})")


if __name__ == "__main__":
    main()
