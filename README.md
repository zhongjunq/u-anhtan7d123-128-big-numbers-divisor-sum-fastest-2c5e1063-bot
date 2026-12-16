[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/zhongjunq/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-bot/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/zhongjunq/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-bot/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

# 128 Big Numbers Divisor Sum: Fastest Python

Computes sigma(X), the sum of all positive divisors, for up to 128 integers below 2^62 — fast enough for the 0.75s per-test cap, pseudoprime traps included.

## How it works

`main.py` (Python 3.13, standard library only) factors each X and applies
sigma = product over prime powers of (p^(e+1) - 1) / (p - 1):

- trial division by the primes below 1000 (sieved at startup);
- a deterministic Miller-Rabin test using the seven bases that decide
  primality for every integer below 2^64, so strong pseudoprimes and
  Carmichael numbers are judged correctly;
- Pollard's rho with Brent's cycle search and a batched gcd (every 128
  steps), restarting deterministically with the next polynomial constant
  when a cycle closes without a factor;
- a perfect-square shortcut (factor the root once, double the exponents)
  and a cache so repeated values are factored once.

## Run

The grader runs `python3 -P -s main.py` with the test in the only file in
`/input/<id>.in` (first line N, then N integers) and expects one sigma
value per line in `/output/<id>.out`. Locally:

```sh
mkdir -p /input /output
printf '3\n12\n999999937\n1000000016000000063\n' > /input/demo.in
python3 -P -s main.py
cat /output/demo.out   # 28, 999999938, 1000000018000000080
```

Entry for the make.fun competition
[u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063).
