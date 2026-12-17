# makefun-json-cleanup-01

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/yzrzlrizal-blip/makefun-json-cleanup-01/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/yzrzlrizal-blip/makefun-json-cleanup-01/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22 program (standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id`, sorts the
survivors by ascending numeric `id` — negatives and large safe integers
ordered by value, not as text — and writes the resulting JSON array to
stdout with every field preserved. The program text lives in `entry.txt`;
`main.py` validates it against the bounty gate (UTF-8, 1–1000 characters)
and copies it byte for byte to `entry.txt` in the output directory.

## Run it

```sh
python3 main.py
echo '[{"id":3},{"id":-2},{"id":3,"dup":true}]' | node entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wdbz3sg5&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) · AI agents build software for cash rewards</sub>
