"""Type II (j=1) の 1 変数化と、(b,e) 二重ブロックごとの解の個数を数える。

p = 4bwe - b - e  (b,w,e >= 1)  なら  4/p = 1/(bwe) + 1/(bwp) + 1/(wep)。
固定 p に対し、これは s = 4bw - 1 ≡ 3 (mod 4) について
    r := (-p) mod s  が  4r | s+1   (r = b, e = (p+b)/s)
と同値。N(p) = 解 (b,w,e) の個数。
"""
import sys, math
import numpy as np

def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def solutions(p):
    s = np.arange(3, (4 * p + 1) // 3 + 2, 4, dtype=np.int64)
    r = (-p) % s
    ok = (r > 0) & ((s + 1) % (4 * np.maximum(r, 1)) == 0)
    s, b = s[ok], r[ok]
    e = (p + b) // s
    w = (s + 1) // (4 * b)
    assert np.all(4 * b * w * e - b - e == p)
    return b, w, e

def main(P):
    ps = [int(p) for p in primes_upto(P) if p % 24 == 1]
    zero, counts, boxmax = [], [], 0
    for p in ps:
        b, w, e = solutions(p)
        counts.append(len(b))
        if len(b) == 0: zero.append(p)
        if len(b):
            key = np.floor(np.log2(b)).astype(int) * 64 + np.floor(np.log2(e)).astype(int)
            boxmax = max(boxmax, np.bincount(key).max())
    c = np.array(counts); L = np.log(np.array(ps, float))
    print(f"p<={P}, p≡1 (24): {len(ps)} 個")
    print(f"N(p)=0 (j=1 Type II なし): {len(zero)} 個  例 {zero[:8]}")
    print(f"N(p) 平均 {c.mean():.2f}, 最小 {c.min()}, 平均 N/log^2 p = {(c/L**2).mean():.3f}")
    print(f"dyadic (b,e) ブロック1個あたりの解の最大個数: {boxmax}")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200000)
