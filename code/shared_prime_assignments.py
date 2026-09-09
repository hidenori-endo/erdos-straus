#!/usr/bin/env python3
"""Exact character assignments for the nine exponent-two Type-II layers.

python3 code/shared_prime_assignments.py --limit 10000000 --sieve-cutoff 101
Standard library only. Character tables are enumerated directly as homomorphisms,
independently of the subgroup enumeration in two_primary_kernels.py.
"""

import argparse
import json
from array import array
from itertools import product
from math import gcd, isqrt, prod


LAYERS = ((1, 1), (2, 2), (2, 4), (3, 3), (3, 9),
          (6, 6), (6, 12), (6, 18), (6, 36))
HARD = (1, 121, 169, 289, 361, 529)


def characters(modulus):
    units = [a for a in range(1, modulus) if gcd(a, modulus) == 1]
    result = []
    for signs in product((1, -1), repeat=len(units)):
        chi = dict(zip(units, signs))
        if chi[1] != 1 or chi[modulus - 1] != -1:
            continue
        if all(chi[a * b % modulus] == chi[a] * chi[b]
               for a in units for b in units):
            result.append(chi)
    return result


def prime_sieve(limit):
    spf = array('I', [0]) * (limit + 1)
    for q in range(2, limit + 1):
        if spf[q] == 0:
            spf[q] = q
            if q <= isqrt(limit):
                for n in range(q * q, limit + 1, q):
                    if spf[n] == 0:
                        spf[n] = q
    return spf


def factors(n, spf):
    result = []
    while n > 1:
        q = spf[n]
        result.append(q)
        while n % q == 0:
            n //= q
    return result


def divisor_hit(primes, modulus):
    # Exponent two means one occurrence of each prime already spans its support.
    residues = {1}
    for q in primes:
        residues |= {a * q % modulus for a in residues}
    return modulus - 1 in residues


def allowed_residues(assignment, q):
    forbidden = {0}
    for (d, e), chi in zip(LAYERS, assignment):
        if gcd(q, 4 * d) == 1 and chi[q % (4 * d)] == -1:
            forbidden.add(-4 * e % q)
    return set(range(q)) - forbidden


def seed_choices(h, tables):
    return [[chi for chi in tables[d]
             if all(chi[q % (4 * d)] == 1 for q in (3, 5, 7)
                    if (h + 4 * e) % q == 0)] for d, e in LAYERS]


def supported_assignments(p, candidates, factor_function):
    valid = []
    for (d, e), chars in zip(LAYERS, candidates):
        primes = factor_function(p + 4 * e)
        valid.append([i for i, chi in enumerate(chars)
                      if all(chi[q % (4 * d)] == 1 for q in primes)])
    return set(product(*valid))


def trial_factors(n):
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


def verify_certificate(filename, tables):
    with open(filename, encoding='utf-8') as source:
        certificate = json.load(source)
    assert certificate['layers'] == [list(layer) for layer in LAYERS]
    assert set(certificate['cover_primes']) == set(map(str, HARD))
    total = 0
    for h in HARD:
        candidates = seed_choices(h, tables)
        covered = set()
        cover = certificate['cover_primes'][str(h)]
        for p in cover:
            assert p >= 11 and p % 840 == h and trial_factors(p) == [p]
            support = supported_assignments(p, candidates, trial_factors)
            assert support, (h, p, 'not a nine-layer survivor')
            for d, e in LAYERS:
                assert not divisor_hit(trial_factors(p + 4 * e), 4 * d)
            covered.update(support)
        expected = set(product(*(range(len(c)) for c in candidates)))
        assert len(expected) == 256 and covered == expected
        total += len(cover)
        print(f'h={h} certificate_primes={len(cover)} covered=256/256')
    print(f'PASS independent trial-division verification; primes={total} assignments=1536')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=1000000)
    parser.add_argument('--sieve-cutoff', type=int, default=101)
    parser.add_argument('--certificate-json', action='store_true',
                        help='emit a greedy prime cover as JSON instead of the report')
    parser.add_argument('--verify-certificates', metavar='FILE',
                        help='verify a prime-cover JSON by independent trial division')
    args = parser.parse_args()
    if args.limit < 12 or args.sieve_cutoff < 7:
        parser.error('require limit >= 12 and sieve-cutoff >= 7')
    tables = {d: characters(4 * d) for d in (1, 2, 3, 6)}
    assert [len(tables[d]) for d in (1, 2, 3, 6)] == [1, 2, 2, 4]
    assert prod(len(tables[d]) for d, _ in LAYERS) == 4096
    if args.verify_certificates:
        verify_certificate(args.verify_certificates, tables)
        return
    report = (lambda *a, **kw: None) if args.certificate_json else print
    small_spf = prime_sieve(args.sieve_cutoff)
    small_primes = [q for q in range(2, args.sieve_cutoff + 1) if small_spf[q] == q]
    choices = {}
    assignments = {}
    witnesses = {}
    hard_counts = {h: 0 for h in HARD}
    survivor_counts = {h: 0 for h in HARD}
    for h in HARD:
        choices[h] = seed_choices(h, tables)
        assignments[h] = list(product(*(range(len(c)) for c in choices[h])))
        assert len(assignments[h]) == 256
        for ids in assignments[h]:
            assignment = [c[i] for c, i in zip(choices[h], ids)]
            for q in small_primes:
                allowed = allowed_residues(assignment, q)
                if 840 % q == 0:
                    assert h % q in allowed, (h, ids, q)
                else:
                    assert len(allowed) >= q - 10, (h, ids, q)
                    assert allowed, (h, ids, q)
        witnesses[h] = {}
        report(f'h={h} choices={[len(c) for c in choices[h]]} '
              f'assignments=256 all_locally_admissible_through={args.sieve_cutoff}', flush=True)

    spf = prime_sieve(args.limit + 144)
    checked_layers = 0
    for block in range(args.limit // 840 + 1):
        for h in HARD:
            p = 840 * block + h
            if not 11 <= p < args.limit or spf[p] != p:
                continue
            hard_counts[h] += 1
            valid = []
            for (d, e), candidates in zip(LAYERS, choices[h]):
                primes = factors(p + 4 * e, spf)
                good = [i for i, chi in enumerate(candidates)
                        if all(chi[q % (4 * d)] == 1 for q in primes)]
                all_good = [chi for chi in tables[d]
                            if all(chi[q % (4 * d)] == 1 for q in primes)]
                assert bool(good) == bool(all_good)
                assert bool(good) != divisor_hit(primes, 4 * d), (p, d, e)
                checked_layers += 1
                valid.append(good)
            if all(valid):
                survivor_counts[h] += 1
                for ids in product(*valid):
                    witnesses[h].setdefault(ids, p)
    for h in HARD:
        realized = witnesses[h]
        report(f'h={h} hard_primes={hard_counts[h]} exact_survivors={survivor_counts[h]} '
              f'realized_assignments={len(realized)}/256 '
              f'latest_first_witness={max(realized.values(), default=0)}')
    report(f'PASS limit={args.limit} hard_primes={sum(hard_counts.values())} '
          f'exact_survivors={sum(survivor_counts.values())} '
          f'checked_layers={checked_layers}; character pruning, exact divisor criterion, '
          'local admissibility')
    if args.certificate_json:
        cover_primes = {}
        for h in HARD:
            remaining = set(assignments[h])
            covers = {p: supported_assignments(p, choices[h], lambda n: factors(n, spf))
                      for p in set(witnesses[h].values())}
            chosen = []
            while remaining:
                if not covers:
                    raise ValueError(f'limit too small: assignments missing for h={h}')
                best = min(covers, key=lambda p: (-len(covers[p] & remaining), p))
                if not covers[best] & remaining:
                    raise ValueError(f'limit too small: assignments missing for h={h}')
                remaining -= covers.pop(best)
                chosen.append(best)
            cover_primes[str(h)] = chosen
        print(json.dumps({'layers': LAYERS, 'search_limit': args.limit,
                          'cover_primes': cover_primes}, indent=2))


if __name__ == '__main__':
    main()
