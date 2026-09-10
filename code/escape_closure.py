#!/usr/bin/env python3
"""Complete finite-state proofs of escape bounds, for all sequence lengths.

python3 -B code/escape_closure.py
uv run --with sympy python -B code/escape_closure.py --sample

The default proof uses only the standard library. It is a closure calculation,
not a search through sequences up to a chosen length or primes up to a cutoff.
See updates/2026-09-10-average-escape-and-square-complement.md for the proof
that capped kernel costs preserve the decision problem.
"""

import argparse
from collections import Counter, deque
from math import gcd, prod
from random import Random

from retro_capture import all_subgroups, layers, residue_dp


HARD = (1, 121, 169, 289, 361, 529)
# Proposed universal bounds; the closure below proves them, rather than
# assuming them in pruning. A state with all costs B+1 refutes the bound.
BOUNDS = (0, 0, 0, 2, 2, 0, 4, 6, 4, 4)


def prove_group(d):
    m, bound = 4 * d, BOUNDS[d - 1]
    cap = bound + 1
    units = [g for g in range(1, m) if gcd(g, m) == 1]
    index = {g: i for i, g in enumerate(units)}
    avoiding = sorted((h for h in all_subgroups(m) if m - 1 not in h),
                      key=lambda h: (len(h), sorted(h)))
    kernels = [h for h in avoiding if not any(h < k for k in avoiding)]
    permutation = {g: [index[g * h % m] for h in units] for g in units}
    outside = {g: tuple(int(g not in h) for h in kernels) for g in units}
    target_bit = 1 << index[m - 1]
    square_group = {g * g % m for g in units}
    square_target = next(iter(square_group - {1})) if len(square_group) == 2 else None
    # The product coordinate permits rigorous conditioning on p mod 840.
    start = (1 << index[1], (0,) * len(kernels), 1)
    parents = {start: None}
    queue = deque([start])
    best = {t: -1 for t in units}
    witnesses = {}
    transitions = 0
    while queue:
        state = queue.popleft()
        subset_mask, costs, total = state
        minimum = min(costs)
        assert minimum <= bound, (m, "bound refuted", state)
        if total == square_target:
            assert minimum == 0, (m, "square-complement lemma", state)
        if minimum > best[total]:
            best[total] = minimum
            witnesses[total] = state
        for g in units:
            new_mask = subset_mask
            for i, destination in enumerate(permutation[g]):
                if subset_mask >> i & 1:
                    new_mask |= 1 << destination
            transitions += 1
            if new_mask & target_bit:
                continue  # Future additions cannot remove the target.
            new_costs = tuple(min(cap, c + a) for c, a in zip(costs, outside[g]))
            new_state = (new_mask, new_costs, total * g % m)
            if new_state not in parents:
                parents[new_state] = (state, g)
                queue.append(new_state)

    # Verify a sharpness witness at every attainable product, using all
    # avoiding subgroups and uncapped counts, independently of state costs.
    words = {}
    for total, state in witnesses.items():
        word = []
        while parents[state] is not None:
            state, g = parents[state]
            word.append(g)
        word.reverse()
        assert prod(word) % m == total
        assert m - 1 not in residue_dp([(g, 1) for g in word], m)
        exact = min(sum(g not in h for g in word) for h in avoiding)
        assert exact == best[total]
        words[total] = word
    assert max(best.values()) == bound
    print(f"d={d} m={m} B={bound} states={len(parents)} transitions={transitions} "
          f"best_by_product={best}")
    return best, words, len(parents), transitions


def prove():
    results = {d: prove_group(d) for d in range(1, 11)}
    print("h B1 B2 B3 B4 B5 B6 B7 B8 B9 B10 totals_D8_D9_D10")
    for h in HARD:
        by_d = {d: max(b for t, b in results[d][0].items()
                       if t % gcd(840, 4 * d) == h % gcd(840, 4 * d))
                for d in results}
        totals = [sum(by_d[d] for d, _ in layers(budget)) for budget in (8, 9, 10)]
        assert totals[0] <= 28 and totals[1] <= 36
        if h in (169, 289, 529):
            assert by_d[5] == by_d[10] == 0 and totals[2] <= 32
        print(h, *(by_d[d] for d in results), totals)

    # Every 4d through d=10 divides 10080, so one residue now fixes all
    # product coordinates simultaneously. This is still only a local upper
    # bound: it does not assert realizability of the maximizing words by p.
    fine_totals = {}
    for h in HARD:
        for residue in range(h, 10080, 840):
            fine_totals[residue] = sum(results[d][0][residue % (4 * d)]
                                      for d, _ in layers(10))
    exceptions = {r: b for r, b in fine_totals.items() if b > 46}
    assert exceptions == {1: 52, 3361: 48, 6721: 48, 4321: 48, 2881: 48}
    assert sum(b <= 44 for b in fine_totals.values()) == 67
    print(f"mod10080: classes={len(fine_totals)} sum_bound_histogram="
          f"{dict(sorted(Counter(fine_totals.values()).items()))} "
          f"exceptions_to_mean_two={dict(sorted(exceptions.items()))}")

    # Under only per-layer group/product conditions, h=1 attains total 52
    # at D=10. These words are independent, NOT factorizations of one p.
    abstract_sum = 0
    for d, e in layers(10):
        candidates = [(b, t) for t, b in results[d][0].items()
                      if t % gcd(840, 4 * d) == 1]
        b, total = max(candidates)
        abstract_sum += b
        print(f"independent h=1 layer=({d},{e}) escape={b} "
              f"word={results[d][1][total]}")
    assert abstract_sum == 52 > 2 * len(layers(10))
    print(f"PASS groups=10 states={sum(r[2] for r in results.values())} "
          f"transitions={sum(r[3] for r in results.values())}; "
          "unbounded-length closure, sharpness, square-complement, average bounds")


def sample(attempts):
    from sympy import factorint, isprime, primerange

    rng = Random(20260911)
    forward = [q for q in primerange(11, 10000) if q % 28 == 3]
    inverse = [q for q in primerange(11, 10000) if q % 28 == 19]
    profile_layers = layers(12)
    hist = Counter()
    survivors = []
    for iteration in range(attempts):
        qs = [rng.choice(forward), rng.choice(forward),
              rng.choice(inverse), rng.choice(inverse)]
        p = prod(qs) - 28
        if p % 840 not in HARD or not isprime(p):
            continue
        for d, e in profile_layers:
            fs = list(factorint(p + 4 * e).items())
            if 4 * d - 1 in residue_dp(fs, 4 * d):
                hist[d] += 1
                break
        else:
            hist[13] += 1
            d = 13
        if d >= 7:
            survivors.append(p)
            print(f"SURVIVOR iteration={iteration} p={p} first_d={d}", flush=True)
        if sum(hist.values()) % 5000 == 0:
            print(f"PROGRESS iteration={iteration} first_hit_counts={dict(hist)}", flush=True)
    print(f"DONE first_hit_counts={dict(hist)} survivors={survivors}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--attempts", type=int, default=2000000)
    args = parser.parse_args()
    if args.attempts < 1:
        parser.error("--attempts must be positive")
    if args.sample:
        sample(args.attempts)
    else:
        prove()
