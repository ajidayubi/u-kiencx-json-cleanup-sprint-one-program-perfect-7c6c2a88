#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""First Wins, True Numeric Order.

Writes one text: a Node.js 22 program (standard library only) that
reads a JSON array of objects from stdin, keeps the first record for
each id, sorts the survivors by ascending numeric id, and writes the
resulting JSON array to stdout with every field preserved.
"""
import os
from pathlib import Path

ENTRY = """// JSON cleanup: the first record for each id wins; survivors are
// sorted by ascending numeric id and written as one JSON array.
const fs = require('node:fs');

const text = fs.readFileSync(0, 'utf8').trim();
const records = text ? JSON.parse(text) : [];

// One pass: index the first record seen for each id. Later duplicates
// are dropped whole, and kept records are never copied or altered,
// so every field of the winning record survives exactly as read.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly instead of subtracting: negatives and large
// safe integers order numerically, with no overflow or string sort.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned) + '\\n');
"""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
