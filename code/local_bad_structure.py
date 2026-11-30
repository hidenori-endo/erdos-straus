"""局所 hit が遅い p (minK_loc(p) > T) の構造を測る。

- 素数 p と一般の整数 p (hard class mod 840) で minK_loc の裾が同じか (素数性が効くか)
- 悪い p で、小さい素数 q≤Q の Jacobi(q,p)=+1 の割合 (指標型の偏り)
- 悪い p で、p≡1 (mod q) の割合 (命題3型の偏り)
"""
import sys, os
from random import Random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structural_placement import min_k_local, is_prime, jacobi, HARD

def primes(n):
    return [q for q in range(3, n + 1) if all(q % r for r in range(2, int(q**.5) + 1))]

def sample(n, prime, ex, rng, cap):
    out = []
    while len(out) < n:
        p = rng.randrange(10**ex // 840, 10**(ex + 1) // 840) * 840 + rng.choice(HARD)
        if prime and not is_prime(p):
            continue
        out.append((min_k_local(p, cap) or 10**9, p))
    return out

def main(n=20000, ex=30, T=60, Q=100, seed=7):
    rng = Random(seed)
    qs = [q for q in primes(Q) if q > 7]          # 3,5,7 は hard class で固定
    for prime in (True, False):
        data = sample(n, prime, ex, rng, 1999)
        tail = {K: sum(m > K for m, _ in data) / n for K in (23, 47, 99)}
        bad = [p for m, p in data if m > T]
        def frac(ps, f):
            return sum(f(q, p) for p in ps for q in qs) / (len(ps) * len(qs)) if ps else float('nan')
        allp = [p for _, p in data]
        qr = lambda q, p: jacobi(q, p) == 1
        one = lambda q, p: p % q == 1
        print(f"{'素数' if prime else '整数'} p∈[1e{ex},1e{ex+1}) n={n}: 裾 " +
              ", ".join(f"P(>{K})={v:.4f}" for K, v in tail.items()))
        print(f"  悪い p (minK_loc>{T}): {len(bad)} 個")
        print(f"  Jacobi(q,p)=+1 の割合 (11≤q≤{Q}): 全体 {frac(allp, qr):.3f} / 悪い p {frac(bad, qr):.3f}")
        print(f"  p≡1 (mod q) の割合:              全体 {frac(allp, one):.3f} / 悪い p {frac(bad, one):.3f}")

if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
