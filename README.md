# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Kkajasd/divsum128-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Kkajasd/divsum128-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

`main.py` reads N then N integers X (2 <= X < 2^62) from `/input/<id>.in`
and writes sigma(X), the sum of all positive divisors of X, one per line
to `/output/<id>.out`. It strips small prime factors with batched
primorial-block gcds, tests primality with deterministic Miller-Rabin for
< 2^64, and factors the rest with Pollard-Brent (batched gcd, constant
retries), then multiplies the prime-power divisor sums.

Run: `python3 -P -s main.py` (reads `$MAKEFUN_INPUT_DIR` or `/input`,
writes `$MAKEFUN_OUTPUT_DIR` or `/output`; stdin/stdout for local testing).
