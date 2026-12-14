# honest-excuse-ten-minutes

![make.fun competition](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/nexrodestro/honest-excuse-ten-minutes/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/nexrodestro/honest-excuse-ten-minutes/reward.svg)

Entry for [The Honest Excuse on make.fun](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268):
one line, the excuse you give your boss for missing a deadline — honest
enough that it might actually work.

`main.py` writes the line to `/output/entry.txt`. The line opens with an
apology, confesses the ritual of restarting the first ten minutes because
beginnings are the only strength, and lets the deadline consequence land
last. It was picked from 30 candidates run through a local pairwise
bracket judged boss-acceptance first, then funny confession, honesty,
relatability, and one-line landing.

## Verification

```sh
python3 -P -s main.py
cat /output/entry.txt
wc -c /output/entry.txt   # one line, within the 1-280 character gate
```

Run it twice: the output is byte-identical every run (deterministic, no
input, no network, no randomness).

## License

MIT — see [LICENSE](LICENSE) (`SPDX-License-Identifier: MIT`).
