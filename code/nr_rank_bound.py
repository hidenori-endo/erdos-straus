"""p≡1 (mod 24) の素数 p について、r≡3 (mod 4) かつ (r/p)=-1 の M 番目の素数 r_M(p) を測る。

零点のない半平面 Re s>θ からの評価 r_M(p) ≪ M log M + (log p)^{1/(1-θ)} (θ=1/2 で (log p)^2)
と比べるため、max r_M/(log p)^2 を M=1,4,17 で出す。標準ライブラリのみ。
"""
import sys, math

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return s

def main(P, Ms=(1, 4, 17), pmin=10**6):
    s = sieve(P)
    small = [r for r in range(3, 20000) if s[r] and r % 4 == 3]
    worst = {M: (0.0, 0, 0) for M in Ms}
    n = 0
    for p in range(25, P + 1, 24):
        if not s[p]: continue
        n += 1
        L2 = math.log(p) ** 2
        found = []
        for r in small:
            if pow(r, (p - 1) // 2, p) == p - 1:
                found.append(r)
                if len(found) == max(Ms): break
        for M in Ms:
            rat = found[M - 1] / L2
            if p >= pmin and rat > worst[M][0]: worst[M] = (rat, p, found[M - 1])
    print(f"p≤{P}, p≡1 (24): {n} 個 (max は p≥{pmin} で取る)")
    for M in Ms:
        rat, p, r = worst[M]
        print(f"M={M:2d}: max r_M/log²p = {rat:.3f}  (p={p}, r_M={r})")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10**7)
