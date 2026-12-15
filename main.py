import os
from math import gcd, isqrt

# Sieve the primes up to 10000 and pack them into blocks whose products
# stay near 4096 bits, so one gcd per block test-strips every prime in it.
LIMIT = 10000
_s = bytearray(b"\x01") * (LIMIT + 1)
_s[0:2] = b"\x00\x00"
for _i in range(2, isqrt(LIMIT) + 1):
    if _s[_i]:
        _s[_i * _i :: _i] = b"\x00" * len(_s[_i * _i :: _i])
PRIMES = [i for i in range(LIMIT + 1) if _s[i]]
BLOCKS = []
_prod, _lo = 1, 0
for _hi, _p in enumerate(PRIMES):
    _prod *= _p
    if _prod.bit_length() > 4096:
        BLOCKS.append((_prod, _lo, _hi + 1))
        _prod, _lo = 1, _hi + 1
if _lo < len(PRIMES):
    BLOCKS.append((_prod, _lo, len(PRIMES)))


def is_prime(n):
    # Deterministic for n < 2^64 with these seven bases.
    if n < 2:
        return False
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    # Brent's cycle search with batched gcd; retry with a new constant
    # whenever a run collapses to n itself.
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g > 1:
                    break
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    # n has no prime factor <= LIMIT left when first called.
    stack = [n]
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        r = isqrt(n)
        if r * r == n:
            stack.append(r)
            stack.append(r)
            continue
        if is_prime(n):
            out[n] = out.get(n, 0) + 1
            continue
        d = pollard(n)
        stack.append(d)
        stack.append(n // d)


def sigma(x):
    if x == 1:
        return 1
    fac = {}
    n = x
    for prod, lo, hi in BLOCKS:
        if n == 1 or gcd(n, prod) == 1:
            continue
        for p in PRIMES[lo:hi]:
            if p * p > n:
                break
            if n % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                fac[p] = e
                if n == 1:
                    break
    factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    except Exception:
        name = None
        import sys

        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    cache = {}
    answers = []
    for x in nums[1 : 1 + nums[0]] if nums else []:
        if x not in cache:
            cache[x] = str(sigma(x))
        answers.append(cache[x])
    text = "\n".join(answers) + ("\n" if answers else "")
    if name is None:
        import sys

        sys.stdout.write(text)
    else:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
