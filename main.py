"""Sum of divisors sigma(X) for up to 128 integers below 2^62.

Trial division by the primes below 1000, a deterministic Miller-Rabin
test for 64-bit integers, and Pollard's rho with Brent's cycle search
(batched gcd, deterministic restarts) factor each X; sigma then follows
from the prime factorisation. Reads the only file in /input and writes
the matching file in /output.
"""

import os
from math import gcd, isqrt

# Sieve the primes below 1000 for trial division.
_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
PRIMES = [i for i, v in enumerate(_sieve) if v]

# Bases that decide primality for every integer below 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (n odd, no small factor)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Return a nontrivial factor of composite n (Pollard-Brent)."""
    c = 1
    while True:
        y, r, g = 2, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for _ in range(128 if r - k > 128 else r - k):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:  # both factors landed in one batch: walk it slowly
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1  # this polynomial cycled without a factor; try the next


def factor(n, mult, out):
    """Add the prime factorisation of n to out, exponents scaled by mult."""
    for p in PRIMES:
        if p * p > n:  # no factor up to sqrt(n): n itself is prime
            out[n] = out.get(n, 0) + mult
            return
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = out.get(p, 0) + e * mult
            if n == 1:
                return
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:  # perfect square: factor the root once, double exponents
        factor(r, mult * 2, out)
    elif is_prime(n):
        out[n] = out.get(n, 0) + mult
    else:
        d = rho(n)
        factor(d, mult, out)
        factor(n // d, mult, out)


def sigma(x):
    factors = {}
    factor(x, 1, factors)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().split()
    numbers = [int(v) for v in data[1 : 1 + int(data[0])]]
    cache = {}
    lines = []
    for x in numbers:
        if x not in cache:
            cache[x] = str(sigma(x))
        lines.append(cache[x])
    out_path = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
    with open(out_path, "w") as f:
        f.write("\n".join(lines) + "\n")
    os.chmod(out_path, 0o644)


main()
