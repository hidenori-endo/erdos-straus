"""Short Egyptian fractions (OpenAI, 2026-09-25) §4 の「小さい余り」と、ES の「余りちょうど 0」の件数比較。

ES: 4/p − 1/x = a/N (a=4x−p, N=px)。a/N = 1/y+1/z ⇔ ∃ d | N², d ≡ −N (mod a)。
hard class の素数 p について x ∈ (p/4, 3p/4] を全部試し、d | N², d ≤ N の (x,d) を数える:
  exact = (d+N) ≡ 0 (mod a)、small = (d+N) mod a < δ·a、exp_exact = Σ_x #{d}/a (一様ランダム仮定の期待値)。
使い方: python3 -B code/short_ef_residue.py [標本数=40] [下限=20000] [上限=60000] [δ=0.01]
"""
import sys
from random import Random

HARD = {1, 121, 169, 289, 361, 529}

def spf_table(n):
    spf = list(range(n + 1))
    for i in range(2, int(n ** .5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def main(n=40, lo=20000, hi=60000, delta=0.01, seed=1):
    spf = spf_table(hi)
    ps = [p for p in range(lo, hi) if spf[p] == p and p % 840 in HARD]
    ps = sorted(Random(seed).sample(ps, min(n, len(ps))))
    print(f"{'p':>6} {'#x':>6} {'avg#div':>8} {'exact':>6} {'small':>7} {'exp_exact':>9}")
    for p in ps:
        exact = small = ndiv = nx = 0
        expct = 0.0
        for x in range(p // 4 + 1, 3 * p // 4 + 1):
            a, N = 4 * x - p, p * x
            f, m = {p: 1}, x
            while m > 1:
                q = spf[m]; f[q] = f.get(q, 0) + 1; m //= q
            ds = [1]
            for q, e in f.items():
                ds = [d * q ** k for d in ds for k in range(2 * e + 1)]
            ds = [d for d in ds if d <= N]
            ndiv += len(ds); nx += 1; expct += len(ds) / a
            for d in ds:
                r = (d + N) % a
                exact += r == 0
                small += r < delta * a
        print(f"{p:>6} {nx:>6} {ndiv / nx:>8.1f} {exact:>6} {small:>7} {expct:>9.2f}")

if __name__ == "__main__":
    a = sys.argv[1:]
    main(*(int(v) for v in a[:3]), *(float(v) for v in a[3:4]))
