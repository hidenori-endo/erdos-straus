"""一般の整数 p (hard class mod 840, p∈[1e30,1e31)) で P(minK_loc>K) の裾を測り、
exp(-c K^α) と exp(-c (log K)^γ) のどちらに合うかを局所傾きで比べる。
使い方: python3 -B code/local_tail.py [標本数] [cap] [seed] [プロセス数]
"""
import sys, os, math
from random import Random
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structural_placement import min_k_local, HARD

def work(args):
    n, cap, seed = args
    rng = Random(seed)
    out = []
    for _ in range(n):
        p = rng.randrange(10**30 // 840, 10**31 // 840) * 840 + rng.choice(HARD)
        out.append(min_k_local(p, cap) or cap + 4)
    return out

def main(n=200000, cap=3999, seed=11, procs=4):
    with Pool(procs) as pool:
        ms = sum(pool.map(work, [(n // procs, cap, seed * 1000 + i) for i in range(procs)]), [])
    N = len(ms)
    Ks = [23, 47, 99, 149, 199, 299, 399, 599, 799]
    rows = [(K, sum(m > K for m in ms) / N) for K in Ks]
    print(f"整数 p, N={N}, cap={cap}, max={max(ms)}")
    prev = None
    for K, b in rows:
        line = f"  P(>{K:3d}) = {b:.2e}"
        if b > 0 and prev and prev[1] > 0:
            y1, y0 = math.log(-math.log(b)), math.log(-math.log(prev[1]))
            line += (f"   傾き d ln(-lnP)/d lnK = {(y1-y0)/(math.log(K)-math.log(prev[0])):.2f}"
                     f"   d ln(-lnP)/d lnlnK = {(y1-y0)/(math.log(math.log(K))-math.log(math.log(prev[0]))):.2f}")
        print(line)
        if b > 0: prev = (K, b)

if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
