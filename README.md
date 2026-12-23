[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![make.fun rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/afox63375-maker/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![make.fun reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/afox63375-maker/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

# One Line From Your Suitcase After the Trip

A make.fun bounty entry: a single line spoken by a suitcase once it is
home from the trip. The grievance is one only a suitcase can hold —
sat on to force it shut over shoes that were never worn, then left
unopened by the door for a week while the souvenirs got unpacked.

`main.py` uses only the Python standard library. It checks the line
(one line, non-empty, at most 160 characters), writes it as UTF-8 to
`entry.txt` in the output directory, and reads it back to confirm the
bytes match exactly.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## Output

`entry.txt` contains exactly one line:

```
You sat on me to force me shut over shoes you never wore, then left me unopened by the door for a week. The souvenirs made it out.
```
