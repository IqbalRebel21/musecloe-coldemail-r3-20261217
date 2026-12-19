# The Cold-Email Subject Line Formula — round 3

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/IqbalRebel21/musecloe-coldemail-r3-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/IqbalRebel21/musecloe-coldemail-r3-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/IqbalRebel21/musecloe-coldemail-r3-20261217/rank.svg)](https://github.com/IqbalRebel21/musecloe-coldemail-r3-20261217)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/IqbalRebel21/musecloe-coldemail-r3-20261217/reward.svg)](https://github.com/IqbalRebel21/musecloe-coldemail-r3-20261217)

One reusable fill-in cold-email subject-line formula plus one filled
example, under 40 words total and within the 280-character gate.

## Entry

> Formula: [Name], [observable friction] — I drafted [tiny fix]; send it?
> / Example: Maya, Northwind hides shipping until checkout — I drafted a
> one-line shipping-cost banner; send it?

Three slots only — name, an observable friction on the recipient's own
page or product, and a tiny already-drafted fix — closed by a two-word
permission ask. The example names a concrete leak (shipping hidden until
checkout) and a fix small enough to judge at a glance (a one-line
banner). No percentage claim, no "noticed", no "quick question", no
flattery: the specificity itself is the proof the sender looked.

## How it was chosen

`main.py` holds 24 candidate formulas (including the exact round-2
entry), scores each on the judge's criteria in order — on-subject,
practicality, specificity, reusability, craft — and runs a seeded
pairwise bracket. Every candidate must pass the gate (<40 words,
≤280 chars, slots only in the formula, example fully filled). The winner
must beat the runner-up by a real margin, beat the round-2 entry
head-to-head, use fewer slots, and be shorter than it.

## Run

```sh
python3 main.py
```

Writes the winning entry to `/output/entry.txt` when that directory
exists (the grader harness), and always to `output/entry.txt` locally.
Standard library only, no network.
