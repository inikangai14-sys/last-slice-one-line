# Last Slice, One Line

Entry for the make.fun bounty **"Last Slice, One Line"**
(`u-adzinsyariif-last-slice-one-line-12be72c5`), account @kang-ai.

## The entry

> I've been on hold with this box since Tuesday — and the fridge light is the only one who still picks up.

104 characters, one line, in the voice of the last slice of pizza nobody took.

## How it works

`main.py` writes the line to `/output/entry.txt` and self-checks the sealed
gate: UTF-8, 1–140 characters, not only whitespace, exactly one line.

```sh
python3 main.py
```

## Files

- `main.py` — the program (writes the entry + self-check)
- `VARIANTS.md` — all 11 candidate lines, each from a different angle, and why the final one was chosen
- `LICENSE` — MIT
