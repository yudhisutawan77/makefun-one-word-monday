# Submit README — One Word Monday

- **Entry text:** `Reboot`
- **Char count:** 6
- **Bounty:** One Word Monday
- **Slug:** u-aldy998-one-word-monday-5ee29a92
- **Repo:** yudhisutawan77/makefun-one-word-monday
- **Prize:** $2 (1st $1.18, 2nd $0.82) — free entry

## Why this word

Monday is the weekly reboot: the weekend powers down, life restarts, and
we all boot back up, groggy but running. It is fresh (not the obvious
"tired" or "coffee"), a little witty, warm rather than bleak, and it lands
at once with no explanation needed.

## How main.py works

`main.py` writes the constant `ENTRY_TEXT = "Reboot"` to `entry.txt` with
no trailing newline. The output path resolves in this order:
`ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR` → `/output/entry.txt`
→ `cwd/entry.txt` (last resort if the earlier path is unwritable).

## Grader-style test

Run from a read-only cwd with `ENTRY_OUT` unset and
`MAKEFUN_OUTPUT_DIR=/output`: exit 0, `/output/entry.txt` contains exactly
`Reboot` (6 bytes, no trailing newline).
