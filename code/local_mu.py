"""局所 hit 数の期待値 μ(K)=E[#{k≤K: 局所 hit}] を一般の整数 p∈[1e30,1e31) (hard class) で測る。
Poisson 近似なら -ln P(minK_loc>K) ≈ μ(K)。使い方: python3 -B code/local_mu.py [標本数]
"""
import sys, os
from random import Random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structural_placement import local_hit, HARD

def main(n=3000, seed=5):
    rng = Random(seed); Ks = (23, 47, 99, 199, 299); tot = dict.fromkeys(Ks, 0)
    for _ in range(n):
        p = rng.randrange(10**30 // 840, 10**31 // 840) * 840 + rng.choice(HARD)
        c = 0
        for k in range(3, max(Ks) + 1, 4):
            c += local_hit(p, k)
            if k in tot: tot[k] += c
    for K in Ks: print(f"μ({K}) = {tot[K]/n:.2f}")

if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
