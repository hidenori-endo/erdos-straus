#!/usr/bin/env python3
"""Fixed-family placement closure: lemmas, realizations, and verification.

Memo: updates/2026-11-30-structural-placement.md

Modes (standard library only):
  python3 -B code/structural_placement.py lemmas  [--kmax 20003] [--dmax 300]
  python3 -B code/structural_placement.py search  --K 23 [--D 0] [--mode pure|prime] [--tmax N] [--want N]
  python3 -B code/structural_placement.py verify  p [p ...] [--K 23] [--D 8]

lemmas : Lemma S (every prime q | (k+1)/4 has Kronecker(q,k)=+1) and Lemma L
         (4e+1 has no divisor = -1 mod 4d(e); chi=(-s/.) is an odd character mod 4s
         trivial on every prime factor of 4e+1).
search : p = M t + 1 with M = M(K,D); keep primes p for which every cofactor
         u_k = C_k/j_k (k<=K) and w_e = (p+4e)/(4e+1) (layers d<=D) is p-pure
         (mode pure) or prime (mode prime, the Dickson pattern).
verify : brute-force check, independent of the construction: factor C_k, build
         Div(C_k^2) mod k, compute minK(p); check every Type II layer d<=D by the
         divisor set of p+4e mod 4d; rebuild an exact ES solution at minK with Fraction.
"""

import argparse
import sys
from fractions import Fraction
from math import gcd, isqrt
from random import Random

SMALL_PRIMES = [q for q in range(2, 2000) if all(q % r for r in range(2, isqrt(q) + 1))]


def is_prime(n):
    if n < 2:
        return False
    for q in SMALL_PRIMES[:40]:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # deterministic for n < 3.3e24
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    if n >= 3_317_044_064_679_887_385_961_981:
        # beyond the deterministic MR range: strong Lucas (=> BPSW), then
        # Pocklington when n-1 factors far enough (always for p = M t + 1, t < M).
        if not _strong_lucas(n):
            return False
        if not _pocklington(n):
            BPSW_ONLY.add(n)
    return True


BPSW_ONLY = set()  # integers > 3.3e24 accepted only as BPSW probable primes


def _strong_lucas(n):
    D = 5
    while True:
        j = jacobi(D, n)
        if j == -1:
            break
        if j == 0 and abs(D) != n:
            return False
        D = -D - 2 if D > 0 else -D + 2
        if D == 13:  # n could be a square
            r = isqrt(n)
            if r * r == n:
                return False
    P, Q = 1, (1 - D) // 4
    d, s = n + 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # compute U_d, V_d, Q^d by binary method
    U, V, Qk = 0, 2, 1
    inv2 = (n + 1) // 2
    for bit in bin(d)[2:]:
        U, V = U * V % n, (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if bit == "1":
            U, V = (P * U + V) * inv2 % n, (D * U + P * V) * inv2 % n
            Qk = Qk * Q % n
    if U == 0 or V == 0:
        return True
    for _ in range(s - 1):
        V = (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if V == 0:
            return True
    return False


def _pocklington(n):
    """Prove n prime if the factored part F of n-1 has F^2 > n."""
    m, F, qs = n - 1, 1, []
    for q in SMALL_PRIMES:
        if m % q == 0:
            qs.append(q)
            while m % q == 0:
                m //= q
                F *= q
    if F * F <= n:
        return False
    for q in qs:
        for a in range(2, 200):
            if pow(a, n - 1, n) != 1:
                raise AssertionError("Fermat failure after BPSW")
            if gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
                break
        else:
            return False
    return True


class Budget(Exception):
    pass


def _brent(n, rng, budget=None):
    if n % 2 == 0:
        return 2
    spent = 0
    while True:
        y, c, m = rng.randrange(1, n), rng.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                spent += m
                if budget is not None and spent > budget:
                    raise Budget(n)
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n, rng=Random(1), budget=None):
    """Return {prime: exponent}. Every returned prime passes is_prime.
    With budget, raise Budget if Pollard-Brent needs more iterations (search only)."""
    out = {}
    for q in SMALL_PRIMES:
        if q * q > n:
            break
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        r = isqrt(m)
        if r * r == m:
            stack += [r, r]
            continue
        f = _brent(m, rng, budget)
        stack += [f, m // f]
    for q in out:
        assert is_prime(q)
    return out


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def kronecker(a, n):
    """Kronecker symbol (a/n) for odd n>0, and for n=2."""
    if n == 2:
        if a % 2 == 0:
            return 0
        return 1 if a % 8 in (1, 7) else -1
    return jacobi(a, n)


def legendre_p(p, q):
    """(p/q) for prime q (Kronecker at q=2)."""
    return kronecker(p, q)


def d_of_e(e):
    d = 1
    for q, a in factor(e).items():
        d *= q ** ((a + 1) // 2)
    return d


def layers(D):
    """All e with d(e) <= D, ordered by (d, e)."""
    out = []
    for e in range(1, D * D + 1):
        d = d_of_e(e)
        if d <= D:
            out.append((d, e))
    return sorted(out)


def shifts(K):
    return list(range(3, K + 1, 4))


def squarefree_kernel(e):
    s = 1
    for q, a in factor(e).items():
        if a % 2:
            s *= q
    return s


def divisor_residues(fac, mod, square=False):
    S = {1 % mod}
    for q, a in fac.items():
        top = 2 * a if square else a
        pw = [pow(q, i, mod) for i in range(top + 1)]
        S = {s * w % mod for s in S for w in pw}
    return S


# ---------------------------------------------------------------- lemmas

def check_lemmas(kmax, dmax):
    # Lemma S: for k = 3 mod 4 and prime q | (k+1)/4, Kronecker(q,k) = +1.
    cnt = 0
    for k in range(3, kmax + 1, 4):
        j = (k + 1) // 4
        for q in factor(j):
            assert kronecker(q, k) == 1, (k, q)
            cnt += 1
    print(f"Lemma S: k<= {kmax}: {cnt} (k,q) pairs, all Kronecker(q,k)=+1")

    # Lemma L.
    lay = layers(dmax)
    chi_checked = set()
    for d, e in lay:
        m = 4 * d
        n = 4 * e + 1
        fac = factor(n)
        S = divisor_residues(fac, m)
        assert (m - 1) not in S, (d, e)
        s = squarefree_kernel(e)
        assert d % s == 0
        for q in fac:
            assert jacobi(-s, q) == 1, (d, e, q)
        if s not in chi_checked:
            chi_checked.add(s)
            per = 4 * s
            # periodic mod 4s on odd positive integers, odd character
            for x in range(1, 3 * per, 2):
                assert jacobi(-s, x) == jacobi(-s, x + per), (s, x)
                if x % per == per - 1:
                    assert jacobi(-s, x) == -1, (s, x)
    print(f"Lemma L: d<= {dmax}: {len(lay)} layers, no divisor of 4e+1 is -1 mod 4d; "
          f"chi=(-s/.) odd mod 4s and trivial on prime factors of 4e+1 "
          f"({len(chi_checked)} kernels s checked)")


# ---------------------------------------------------------------- construction

def modulus(K, D):
    """M(K,D): lcm of 840, every k<=K, every 4d (d<=D), and N*rad(N) for
    N in {k+1} U {4e+1}. Then p = 1 mod M forces j_k || C_k and (4e+1) || p+4e
    on the M-part."""
    from math import lcm
    M = 840
    for k in shifts(K):
        M = lcm(M, k)
        N = k + 1
        M = lcm(M, N * rad(N))
    for d, e in layers(D) if D else []:
        M = lcm(M, 4 * d)
        N = 4 * e + 1
        M = lcm(M, N * rad(N))
    return M


def rad(n):
    r = 1
    for q in factor(n):
        r *= q
    return r


RHO_BUDGET = 200000


def cofactor_ok(p, u, mode, chi):
    """mode prime: u is prime. mode pure: every prime factor q of u has chi(q)=+1."""
    if mode == "prime":
        return u > 1 and is_prime(u) and chi(u) == 1
    try:
        fac = factor(u, budget=RHO_BUDGET)
    except Budget:
        return False  # not certified; counted as a rejection
    return all(chi(q) == 1 for q in fac)


def search(K, D, mode, tmax, want, t0=1):
    M = modulus(K, D)
    print(f"K={K} D={D} mode={mode}: M={M} (log10 {len(str(M)) - 1})")
    lay = layers(D) if D else []
    found = []
    nprime = 0
    for t in range(t0, t0 + tmax):
        p = M * t + 1
        if not is_prime(p):
            continue
        nprime += 1
        ok = True
        for k in shifts(K):
            C = (p + k) // 4
            j = (k + 1) // 4
            assert C % j == 0
            u = C // j
            if not cofactor_ok(p, u, mode, lambda q: legendre_p(p, q)):
                ok = False
                break
        if ok:
            for d, e in lay:
                n = p + 4 * e
                N = 4 * e + 1
                assert n % N == 0
                s = squarefree_kernel(e)
                if not cofactor_ok(p, n // N, mode, lambda q: kronecker(-s, q)):
                    ok = False
                    break
        if ok:
            found.append(p)
            print(f"  t={t} p={p}")
            if len(found) >= want:
                break
    print(f"  primes tested {nprime}, realizations {len(found)}")
    return found


# ---------------------------------------------------------------- verification

def shift_hit(p, k):
    C = (p + k) // 4
    fac = factor(C)
    S = divisor_residues(fac, k, square=True)
    t1 = (-pow(4, -1, k)) % k
    t2 = (-C) % k
    return (t1 in S) or (t2 in S), fac


def es_solution(p, k, fac):
    """Find delta | p^2 C^2 with delta = -pC mod k and return (x,y,z)."""
    C = (p + k) // 4
    divs = [1]
    for q, a in fac.items():
        divs = [d * q ** i for d in divs for i in range(2 * a + 1)]
    for e in sorted(divs):
        for delta in (e, p * e, p * p * e):
            if (delta + p * C) % k == 0:
                y = (p * C + delta) // k
                z = (p * C + (p * C) ** 2 // delta) // k
                assert Fraction(4, p) == Fraction(1, C) + Fraction(1, y) + Fraction(1, z)
                return (C, y, z)
    return None


def min_k(p, kcap=100000):
    for k in range(3, kcap + 1, 4):
        hit, fac = shift_hit(p, k)
        if hit:
            return k, fac
    return None, None


def layer_first_success(p, D):
    for d, e in layers(D):
        n = p + 4 * e
        S = divisor_residues(factor(n), 4 * d)
        if (4 * d - 1) in S:
            return (d, e)
    return None


def verify(ps, K, D):
    for p in ps:
        assert is_prime(p) and p % 840 == 1
        bad = [k for k in shifts(K) if shift_hit(p, k)[0]]
        k0, fac = min_k(p)
        sol = es_solution(p, k0, fac)
        assert sol is not None
        lay = layer_first_success(p, D) if D else None
        print(f"p={p}: shifts k<={K} hit: {bad or 'none'}; minK={k0}; "
              f"first Type II layer success (d,e) with d<={D}: {lay}; "
              f"ES solution x={sol[0]} verified")


# ---------------------------------------------------------------- local certificates

def local_hit(p, k):
    """Hit of -1/4 or -C_k by Div(f^2) mod k, f = k-smooth part of C_k (trial division only)."""
    C = (p + k) // 4
    fac = {}
    for q in SMALL_PRIMES:
        if q > k:
            break
        while C % q == 0:
            fac[q] = fac.get(q, 0) + 1
            C //= q
    S = divisor_residues(fac, k, square=True)
    t1 = (-pow(4, -1, k)) % k
    t2 = (-((p + k) // 4)) % k
    return (t1 in S) or (t2 in S)


def min_k_local(p, kcap=1999):
    for k in range(3, kcap + 1, 4):
        if local_hit(p, k):
            return k
    return None


HARD = (1, 121, 169, 289, 361, 529)


def local_survey(seed=20261130):
    from math import log
    rng = Random(seed)
    print("minK_loc(p): least k with a hit by k-smooth divisors of C_k^2 (trial division only)")
    # exhaustive: hard primes below 10^7
    worst, cnt, tot = (0, 0), 0, 0
    for p in range(1, 10**7, 840):
        for h in HARD:
            q = p - 1 + h
            if q > 10 and is_prime(q):
                m = min_k_local(q)
                cnt += 1
                tot += m
                worst = max(worst, (m, q))
    print(f"  all hard p<1e7: {cnt} primes, mean {tot/cnt:.2f}, max minK_loc={worst[0]} at p={worst[1]}"
          f" (log p={log(worst[1]):.1f})")
    for ex in (12, 18, 30, 60, 100):
        ms, worst = [], (0, 0)
        while len(ms) < 2000:
            q = rng.randrange(10**ex // 840, 10**(ex + 1) // 840) * 840 + rng.choice(HARD)
            if is_prime(q):
                m = min_k_local(q)
                ms.append(m)
                worst = max(worst, (m, q))
        print(f"  random hard p in [1e{ex},1e{ex+1}): 2000 primes, mean {sum(ms)/len(ms):.2f}, "
              f"max {worst[0]} (log p={log(worst[1]):.1f})")
    # tail of minK_loc at p ~ 1e30
    ms = []
    while len(ms) < 20000:
        q = rng.randrange(10**30 // 840, 10**31 // 840) * 840 + rng.choice(HARD)
        if is_prime(q):
            ms.append(min_k_local(q, 3999) or 10**9)
    print("  tail at [1e30,1e31), 20000 hard primes: " + ", ".join(
        f"P(>{K})={sum(m > K for m in ms) / len(ms):.5f}" for K in (23, 47, 99, 199, 399)) +
        f"; max {max(ms)}")
    # adversarial: p = 1 mod lcm(1..Y)
    from math import lcm
    for Y in (20, 40, 60, 80, 120):
        L = 1
        for i in range(1, Y + 1):
            L = lcm(L, i)
        L = lcm(L, 840)
        t = 1
        while not is_prime(L * t + 1):
            t += 1
        q = L * t + 1
        print(f"  p = 1 mod lcm(1..{Y}) (p={'%.3e' % q}, log p={log(q):.1f}): minK_loc={min_k_local(q, 20000)}, "
              f"minK={min_k(q, 4000)[0] if Y <= 40 else 'skipped'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["lemmas", "search", "verify", "local"])
    ap.add_argument("ps", nargs="*", type=int)
    ap.add_argument("--kmax", type=int, default=20003)
    ap.add_argument("--dmax", type=int, default=300)
    ap.add_argument("--K", type=int, default=23)
    ap.add_argument("--D", type=int, default=0)
    ap.add_argument("--mode", choices=["pure", "prime"], default="pure")
    ap.add_argument("--tmax", type=int, default=200000)
    ap.add_argument("--want", type=int, default=5)
    a = ap.parse_args()
    if a.cmd == "lemmas":
        check_lemmas(a.kmax, a.dmax)
    elif a.cmd == "search":
        found = search(a.K, a.D, a.mode, a.tmax, a.want)
        if found:
            verify(found, a.K, max(a.D, 8))
    elif a.cmd == "local":
        local_survey()
    else:
        verify(a.ps, a.K, a.D)


if __name__ == "__main__":
    sys.exit(main())
