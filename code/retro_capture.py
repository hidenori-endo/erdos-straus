#!/usr/bin/env python3
"""Verify the retro-capture counterexample without third-party dependencies.

Default: trial division, complete divisor lists, and all unit subgroups.
Optional discovery replay: uv run --with sympy python code/retro_capture.py --search
The search is a structured sample, not an exhaustive interval scan.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod
from random import Random


P = 4570564671121
# Complete factorizations of P+4e. Every asserted prime is checked below.
FACTORS = {
    1: [(5, 3), (36564517369, 1)],
    2: [(3, 1), (211, 1), (7220481313, 1)],
    4: [(17, 1), (19, 1), (14150355019, 1)],
    3: [(872863, 1), (5236291, 1)],
    9: [(4570564671157, 1)],
    8: [(3, 2), (13, 1), (929, 1), (42050221, 1)],
    16: [(5, 1), (23, 1), (39744040619, 1)],
    5: [(3, 1), (7, 1), (41, 1), (5308437481, 1)],
    25: [(4570564671221, 1)],
    6: [(5, 1), (11, 2), (821, 1), (9201769, 1)],
    12: [(7, 1), (2459, 1), (265529813, 1)],
    18: [(29, 1), (773, 1), (203888329, 1)],
    36: [(5, 1), (914112934253, 1)],
    7: [(103, 1), (1783, 1), (4651, 1), (5351, 1)],
    49: [(283, 1), (48259, 1), (334661, 1)],
    32: [(3, 1), (1523521557083, 1)],
    64: [(708481, 1), (6451217, 1)],
    27: [(71, 1), (64374150299, 1)],
}


@lru_cache(None)
def trial_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % q for q in range(3, isqrt(n) + 1, 2))


def root(e):
    """Smallest d for which e divides d squared."""
    d, q = 1, 2
    while q * q <= e:
        a = 0
        while e % q == 0:
            e //= q
            a += 1
        d *= q ** ((a + 1) // 2)
        q += 1
    return d * e


def layers(dmax):
    return [(d, e) for d in range(1, dmax + 1)
            for e in range(d, d * d + 1) if root(e) == d]


def divisors(factors):
    result = [1]
    for q, a in factors:
        result = [v * q**j for v in result for j in range(a + 1)]
    return result


def residue_dp(factors, modulus):
    result = {1}
    for q, a in factors:
        for _ in range(a):
            result |= {v * q % modulus for v in result}
    return result


def all_subgroups(modulus):
    units = [v for v in range(1, modulus) if gcd(v, modulus) == 1]
    found = {frozenset({1})}
    queue = list(found)
    for h in queue:
        for g in units:
            extension = set(h)
            power = g
            while power not in h:
                extension.update(v * power % modulus for v in h)
                power = power * g % modulus
            extension = frozenset(extension)
            if extension not in found:
                found.add(extension)
                queue.append(extension)
    return found


def escape(factors, modulus):
    return min(sum(a for q, a in factors if q % modulus not in h)
               for h in all_subgroups(modulus) if modulus - 1 not in h)


def verify():
    assert trial_prime(P) and P % 840 == 1
    expected = layers(8) + [(9, 27)]
    assert set(FACTORS) == {e for _, e in expected}
    for d, e in expected:
        factors = FACTORS[e]
        assert len({q for q, _ in factors}) == len(factors)
        assert all(a > 0 and trial_prime(q) for q, a in factors)
        n, modulus = P + 4 * e, 4 * d
        assert prod(q**a for q, a in factors) == n
        ds = divisors(factors)
        residues = {v % modulus for v in ds}
        assert residues == residue_dp(factors, modulus)
        hits = [v for v in ds if v % modulus == modulus - 1]
        assert bool(hits) == (d == 9)
        b = None if hits else escape(factors, modulus)
        if (d, e) == (7, 7):
            assert b == 4
        print(f"({d},{e}) residues={sorted(residues)} escape={b} hit={bool(hits)}")
        if hits:
            ell = min(hits)
            k = n // ell
            assert (P + k) % 4 == 0
            c = (P + k) // 4
            assert c * c % e == 0
            assert (e + c) % k == 0 and (c * c // e + c) % k == 0
            y, z = P * ((e + c) // k), P * ((c * c // e + c) // k)
            assert Fraction(4, P) == Fraction(1, c) + Fraction(1, y) + Fraction(1, z)
            print(f"ES solution: {c}, {y}, {z}; k={k}; divisor={ell}")
    print("PASS: prime and all factors by trial division; 17 missed layers through D=8; "
          "escape(7,7)=4; first hit d=9; exact ES identity")


def search(attempts):
    # Sympy is used only for discovery; the fixed certificate verifier above
    # neither imports it nor relies on its primality/factorization routines.
    from sympy import factorint, isprime, primerange

    rng = Random(20260910)
    forward = [q for q in primerange(11, 10000) if q % 28 == 3]
    inverse = [q for q in primerange(11, 10000) if q % 28 == 19]
    earlier = layers(6)
    hard_count = 0
    for iteration in range(attempts):
        factors = [rng.choice(forward), rng.choice(forward),
                   rng.choice(inverse), rng.choice(inverse)]
        p = prod(factors) - 28
        if p % 840 not in (1, 121, 169, 289, 361, 529) or not isprime(p):
            continue
        hard_count += 1
        if all(4 * d - 1 not in residue_dp(list(factorint(p + 4 * e).items()), 4 * d)
               for d, e in earlier):
            print(f"FOUND p={p} factors={factors} iteration={iteration} "
                  f"hard_candidates={hard_count}")
            return
        if hard_count % 1000 == 0:
            print(f"iteration={iteration} hard_candidates={hard_count}", flush=True)
    print(f"No witness in {attempts} structured samples; hard_candidates={hard_count}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true")
    parser.add_argument("--attempts", type=int, default=400000)
    args = parser.parse_args()
    if args.attempts < 1:
        parser.error("--attempts must be positive")
    if args.search:
        search(args.attempts)
    else:
        verify()
