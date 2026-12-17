# Respected Its Privacy

[![make.fun](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/androyesfernandez/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/androyesfernandez/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

An entry for the make.fun bounty
[u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8),
for the repository
androyesfernandez/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.

## What it does

`main.py` deterministically writes one fixed line — the entry text — to
`/output/entry.txt`, with no trailing newline. Before writing, it checks
that the line is between 1 and 280 characters long and is not only
whitespace. It creates the `/output` directory if that directory does not
already exist. Only the Python standard library is used, and repeated runs
produce byte-identical output.

## How to run

```sh
python3 main.py
```

After a successful run, the entry line is at `/output/entry.txt`.
