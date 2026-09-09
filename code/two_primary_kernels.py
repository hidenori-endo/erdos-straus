#!/usr/bin/env python3
"""Independently audit involution-avoiding kernels, using all unit subgroups.

python3 code/two_primary_kernels.py --dmax 32 --samples 128
No third-party dependencies. Finite audits supplement, rather than prove, the
range-free arguments in updates/2026-09-09-two-primary-kernel-compression.md.
"""

import argparse
from itertools import combinations_with_replacement
from math import exp, gcd, log
from random import Random


def prime_factors(n):
    result = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            result.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        result.append(n)
    return result


def subgroups(units, modulus):
    """Breadth-first closure by adjoining each possible group element."""
    identity = frozenset({1})
    found = {identity}
    queue = [identity]
    for subgroup in queue:
        for g in units:
            if g in subgroup:
                continue
            enlarged = set(subgroup)
            power = g
            while power not in subgroup:
                enlarged.update(h * power % modulus for h in subgroup)
                power = power * g % modulus
            enlarged = frozenset(enlarged)
            if enlarged not in found:
                found.add(enlarged)
                queue.append(enlarged)
    return queue


def quotient_order(g, subgroup, modulus):
    power, order = g, 1
    while power not in subgroup:
        power = power * g % modulus
        order += 1
    return order


def formula_counts(units, modulus):
    """Count kernels by order from torsion sizes, not subgroup enumeration."""
    torsion = []
    exponent = 1
    while True:
        size = sum(pow(g, 2**exponent, modulus) == 1 for g in units)
        if torsion and size == torsion[-1]:
            break
        torsion.append(size)
        exponent += 1
    result = {2: torsion[0] // 2}
    for a in range(2, len(torsion) + 1):
        numerator = torsion[a - 1] - torsion[a - 2]
        assert numerator % 2**a == 0
        if numerator:
            result[2**a] = numerator // 2**a
    return result


def subset_products(sequence, modulus):
    result = {1}
    for g in sequence:
        result |= {s * g % modulus for s in result}
    return result


def audit_group(d, samples, rng):
    modulus = 4 * d
    units = [g for g in range(1, modulus) if gcd(g, modulus) == 1]
    all_groups = subgroups(units, modulus)
    avoiding = [h for h in all_groups if modulus - 1 not in h]
    maximal = [h for h in avoiding if not any(h < k for k in avoiding)]
    kernels = []
    counts = {}
    for h in avoiding:
        index = len(units) // len(h)
        cyclic = any(quotient_order(g, h, modulus) == index for g in units)
        if index & (index - 1) == 0 and cyclic:
            kernels.append(h)
            counts[index] = counts.get(index, 0) + 1
    assert set(kernels) == set(maximal), (d, "maximal classification")
    assert counts == formula_counts(units, modulus), (d, counts)

    # Deterministically exhaustive short multisets for the smaller groups.
    sequences = []
    if len(units) <= 16:
        for size in range(5):
            sequences.extend(combinations_with_replacement(units, size))
    sequences.extend(
        tuple(rng.choices(units, k=rng.randrange(2 * len(units) + 1)))
        for _ in range(samples)
    )
    misses = 0
    for sequence in sequences:
        cost = lambda h: sum(g not in h for g in sequence)
        assert min(map(cost, avoiding)) == min(map(cost, kernels)), (d, sequence)
        products = subset_products(sequence, modulus)
        if modulus - 1 not in products:
            misses += 1
            stabilizer = frozenset(
                g for g in units if {g * s % modulus for s in products} == products
            )
            assert stabilizer in avoiding
            assert cost(stabilizer) <= len(units) // len(stabilizer) - 2
    return len(units) // 2, counts, len(sequences), misses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dmax", type=int, default=32)
    parser.add_argument("--samples", type=int, default=128)
    args = parser.parse_args()
    if not 1 <= args.dmax <= 64 or args.samples < 0:
        parser.error("require 1 <= dmax <= 64 and samples >= 0")
    rng = Random(20260909)
    old_log = new_log = quadratic_log = 0.0
    layers = sequence_count = miss_count = 0
    print("d old_characters maximal_kernels kernels_by_index")
    for d in range(1, args.dmax + 1):
        old, counts, sequences, misses = audit_group(d, args.samples, rng)
        new = sum(counts.values())
        weight = 2 ** len(prime_factors(d))
        assert counts[2] == weight, (d, "quadratic kernel count")
        layers += weight
        old_log += weight * log(old)
        new_log += weight * log(new)
        quadratic_log += weight * log(weight)
        sequence_count += sequences
        miss_count += misses
        print(d, old, new, counts)
        if d in (8, 16, 24, 32, 64):
            print(f"budget D={d} L={layers} log_C={old_log:.6f} "
                  f"log_M={new_log:.6f} log_quadratic={quadratic_log:.6f} "
                  f"old_base={exp(old_log/layers):.6f} "
                  f"new_base={exp(new_log/layers):.6f}")
        for cutoff in range(d.bit_length()):
            lower = (cutoff + 1) * log(2) * (layers - 2**cutoff * d)
            assert quadratic_log + 1e-9 >= lower
    # Projection alone cannot bound the multiplicity allowance: in C_6,
    # two copies each of +1 and -1 miss 3, with escape four, despite |G_2|=2.
    exponents = {a - b for a in range(3) for b in range(3)}
    assert {x % 6 for x in exponents} == {0, 1, 2, 4, 5}
    print(f"PASS groups={args.dmax} sequences={sequence_count} misses={miss_count}; "
          "classification, exact escape compression, quotient bound, count formula")


if __name__ == "__main__":
    main()
