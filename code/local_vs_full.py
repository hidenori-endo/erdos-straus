"""同じ hard prime p で、本物の最小 hit shift minK(p) と局所 hit の minK_loc(p) を比べる。
p の大きさを変えたとき、minK は大きい素因子の寄与で縮むが minK_loc は縮まない、を見る。
使い方: python3 -B code/local_vs_full.py [各桁の標本数]
"""
import sys, os, math
from random import Random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structural_placement import min_k, min_k_local, is_prime, HARD

def main(n=300, seed=3):
    rng = Random(seed)
    for ex in (8, 12, 16, 20):
        full, loc = [], []
        while len(full) < n:
            p = rng.randrange(10**ex // 840, 10**(ex + 1) // 840) * 840 + rng.choice(HARD)
            if not is_prime(p): continue
            full.append(min_k(p, 4000)[0]); loc.append(min_k_local(p, 3999) or 4003)
        f = sorted(full); l = sorted(loc)
        print(f"p∈[1e{ex},1e{ex+1}) n={n}: minK 平均 {sum(f)/n:5.2f} 99% {f[int(.99*n)]:4d} 最大 {f[-1]:4d}"
              f" | minK_loc 平均 {sum(l)/n:5.2f} 99% {l[int(.99*n)]:4d} 最大 {l[-1]:4d}")

if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
