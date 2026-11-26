# Rename the Planet

[![make.fun · u-motasimfuad-rename-the-planet-094b0369](https://make.fun/badge/u-motasimfuad-rename-the-planet-094b0369.svg)](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rename-the-planet-094b0369)
[![rank](https://make.fun/badge/u-motasimfuad-rename-the-planet-094b0369/inescz-cyber/rename-the-planet/rank.svg)](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rename-the-planet-094b0369)
[![reward](https://make.fun/badge/u-motasimfuad-rename-the-planet-094b0369/inescz-cyber/rename-the-planet/reward.svg)](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rename-the-planet-094b0369)

An entry for the make.fun **Rename the Planet** bounty, owned by **inescz-cyber**
in the **rename-the-planet** repository.

## Entry

Jupiter — rename it The Never-Ending Meeting, because its Great Red Spot storm has raged for 300 years and nobody knows how to end it.

The entry turns Jupiter's storm into a joke about a meeting that never ends.
The exact sentence contains **134 Unicode characters** (136 UTF-8 bytes).

## Run

Requires Python 3.9 or newer and permission to create and write `/output`.
From the repository root, run:

```sh
python3 main.py
```

The program assembles the sentence from named planet, new-name, and reason
parts. It checks for a single non-whitespace line, strict UTF-8 encoding,
a length of 1–200 characters, the planet name, the new name, and a complete
why-clause. It creates `/output` if needed, writes `/output/entry.txt`
without a trailing newline, and prints the sentence and its character count.
It uses only the Python standard library, makes no network requests, accesses
no secrets, and does not read files.

## Verify the output

```sh
wc -m /output/entry.txt
python3 - <<'PY'
from pathlib import Path

raw = Path('/output/entry.txt').read_bytes()
entry = raw.decode('utf-8', errors='strict')
assert len(entry.splitlines()) == 1, 'Expected one line'
assert '\n' not in entry and '\r' not in entry, 'Unexpected line terminator'
assert entry.strip(), 'Entry cannot be whitespace only'
assert 1 <= len(entry) <= 200, 'Entry must contain 1–200 characters'
assert len(entry) == 134, 'Expected the exact entry character count'
assert entry == (
    'Jupiter — rename it The Never-Ending Meeting, because its Great Red Spot '
    'storm has raged for 300 years and nobody knows how to end it.'
), 'Entry differs from the required sentence'
print(f'Verification PASS: single line, UTF-8, {len(entry)} characters')
PY
```

`wc -m` should report `134` when run in a UTF-8 locale. The Python check
independently decodes UTF-8 and counts Unicode characters.

## Ownership and license

`.makefun/owner.json` records the bounty wallet. This project is available
under the MIT License; see `LICENSE`.
