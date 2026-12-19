# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/qsc985/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/qsc985/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A make.fun judged-text entry: `main.py` writes one short Node program,
`main.mjs`, to `/output/entry.txt`. That program deduplicates CSV files:
for every `/input/<id>.in` it writes `/output/<id>.out` with the header
printed once unchanged and exact duplicate data rows removed, keeping the
first occurrence in original order.

The Node program is built for speed and leanness: one synchronous read,
a single `indexOf('\n')` scan (no `split()` array of every line), a `Set`
of whole lines already kept (one hash lookup per row, via a size check),
and one `join` + write. It ignores a single trailing empty line, treats
CRLF rows the same as LF rows, accepts a missing final newline, and ends
every output line with a newline. No dependencies beyond `node:fs`.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Save the entry text as `main.mjs`, put CSV files in `/input/` as
`<id>.in`, then run `node main.mjs` to get deduplicated `<id>.out`
files in `/output/`.
