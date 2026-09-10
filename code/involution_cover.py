#!/usr/bin/env python3
"""Audit the fixed-point-free pair cover and its explicit assignment cost.

The range-free argument is in the accompanying update; short exhaustive and
random sequence checks here are verification, not its logical basis.
"""

import argparse
from itertools import combinations_with_replacement, product
from math import gcd, log
from random import Random

from two_primary_kernels import formula_counts, prime_factors, subset_products


def pairs(modulus):
    units = {a for a in range(1, modulus) if gcd(a, modulus) == 1}
    result = []
    while units:
        a = min(units)
        b = -pow(a, -1, modulus) % modulus
        assert a != b and a * b % modulus == modulus - 1
        assert -pow(b, -1, modulus) % modulus == a
        units.remove(a)
        units.remove(b)
        result.append((a, b))
    assert result[0] == (1, modulus - 1)
    return result


def audit(dmax, samples):
    rng = Random(20260912)
    sequence_count = miss_count = 0
    layers = pair_bits = 0
    kernel_log = 0.0
    phi_sum = 0
    for d in range(1, dmax + 1):
        modulus = 4 * d
        orbits = pairs(modulus)
        units = sorted(a for pair in orbits for a in pair)
        phi = len(units)
        assert len(orbits) == phi // 2
        # For small groups, enumerate the whole proposed cover independently.
        if phi <= 16:
            cover = {frozenset((1,) + choices)
                     for choices in product(*orbits[1:])}
            assert len(cover) == 2 ** (phi // 2 - 1)
            assert all(len(t) == phi // 2 and modulus - 1 not in t for t in cover)
        else:
            cover = None

        def check(sequence):
            nonlocal sequence_count, miss_count
            sequence_count += 1
            support = set(sequence)
            exact = subset_products(sequence, modulus)
            if modulus - 1 in exact:
                return
            miss_count += 1
            assert modulus - 1 not in support
            assert all(not (a in support and b in support) for a, b in orbits)
            assert len(support) <= phi // 2
            chosen = {1}
            for a, b in orbits[1:]:
                chosen.add(b if b in support else a)
            assert support <= chosen and len(chosen) == phi // 2
            if cover is not None:
                assert frozenset(chosen) in cover

        if phi <= 16:
            for size in range(5):
                for sequence in combinations_with_replacement(units, size):
                    check(sequence)
        for _ in range(samples):
            check(rng.choices(units, k=rng.randrange(2 * phi + 1)))

        weight = 2 ** len(prime_factors(d))
        layers += weight
        pair_bits += weight * (phi // 2 - 1)
        kernel_log += weight * log(sum(formula_counts(units, modulus).values()))
        phi_sum += sum(gcd(a, d) == 1 for a in range(1, d + 1))
        assert phi_sum >= d * d / 8
        assert pair_bits >= phi_sum - layers
        assert layers <= d * (1 + log(d)) + 1e-9
        if d in (8, 10, 16, 24, 32) or d == dmax:
            print(f"D={d} L={layers} dimension={1+layers/2:g} "
                  f"pair_bits={pair_bits} log_pair_cover={pair_bits*log(2):.6f} "
                  f"log_kernel_assignments={kernel_log:.6f}")

    # Pair compatibility is only necessary: multiplicity can still hit -1.
    assert all(not (a in {3} and b in {3}) for a, b in pairs(28))
    assert 27 in subset_products([3, 3, 3], 28)
    # The previous arithmetic counterexample has no exceptional prime residue
    # at all for a suitable pair cover, despite character escape four.
    witness = [103 % 28, 1783 % 28, 4651 % 28, 5351 % 28]
    assert 27 not in subset_products(witness, 28)
    assert all(not (a in witness and b in witness) for a, b in pairs(28))
    print(f"PASS groups={dmax} sequences={sequence_count} misses={miss_count}; "
          "involution, support cover, cover counts, entropy lower bound")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dmax", type=int, default=32)
    parser.add_argument("--samples", type=int, default=128)
    args = parser.parse_args()
    if not 1 <= args.dmax <= 256 or args.samples < 0:
        parser.error("require 1<=dmax<=256 and samples>=0")
    audit(args.dmax, args.samples)
