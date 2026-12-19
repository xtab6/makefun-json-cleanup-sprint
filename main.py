"""Write the JSON cleanup program (Node.js 22, standard library only).

The judged text is the JavaScript source below: it reads a JSON array of
records from stdin, keeps the first record seen for each id, sorts the
survivors by ascending numeric id, and writes them to stdout with every
field preserved.
"""

import os

PROGRAM = '''// JSON cleanup: first record per id wins, then sort by numeric id.
// Reads a JSON array of objects from stdin, writes the cleaned array
// to stdout. Node.js 22, standard library only.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass, O(n): a Map remembers the first record for each id, so
// later duplicates (whatever data they carry) are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric comparison, so negative ids sort before positive ones and
// large safe integers never collapse through subtraction rounding.
// Records are emitted untouched, so every field (and its order) survives.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
'''


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
