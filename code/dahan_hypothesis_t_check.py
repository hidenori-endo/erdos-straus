"""Dahan (arXiv:2611.08717) の Hypothesis T と §7 の witness の数値確認。CPU のみ、数十秒。

(1) Lemma 7.2 の witness s = 4uav - 1 (= pq) について、剰余 -u a^{-1} mod s は
    -4u^2 v mod s に等しい (a * 4uv ≡ 1 mod s)。逆元を含まない明示式なので、
    Bonferroni 項 1 個 (|F|=1) には Kloosterman 分数は現れない。
(2) Hypothesis T (Thm 9.7(b)): n ≡ 1 (mod 24) の素数 n ごとに、
    P_NR(n) = {p ≡ 3 (mod 4) 素数 : (n/p) = -1} の中で
    -1 ∈ D(K_p) = {d1/d2 mod p : d1,d2 | K_p},  K_p = (n+p)/4
    を満たす最小の p を求める。T は p_min ≤ (log n)^A (A > 5) を主張する。
    あわせて、d1 + d2 = p そのもの (Dahan (171) の a = 1、本リポジトリの j=1) で
    捕まる割合と、P_NR に限らず全ての素数 p ≡ 3 (mod 4) を許した場合の最小 shift も記録する。

usage: uv run --with numpy python -B code/dahan_hypothesis_t_check.py 2000000
"""
import math
import sys

import numpy as np


def spf_fast(n):
    spf = np.arange(n + 1, dtype=np.int64)
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            blk = spf[i * i :: i]
            m = blk == np.arange(i * i, n + 1, i)
            blk[m] = i
    return spf


def factor(k, spf):
    out = {}
    while k > 1:
        q = int(spf[k])
        out[q] = out.get(q, 0) + 1
        k //= q
    return out


def divisors(fac):
    ds = [1]
    for q, e in fac.items():
        ds = [d * q ** j for d in ds for j in range(e + 1)]
    return ds


def encounter(K, p, spf):
    """-1 ∈ D(K) mod p なら (True, d1+d2 == p となる組が存在するか)。"""
    ds = divisors(factor(K, spf))
    res = {d % p for d in ds}
    hit = any((-r) % p in res for r in res)
    if not hit:
        return False, False
    exact = any((p - d) in set(ds) for d in ds if d < p)
    return True, exact


def check_residue_identity(J=30, V=30):
    bad = 0
    for u in range(1, J + 1):
        for a in range(1, J + 1):
            if math.gcd(u, a) != 1:
                continue
            for v in range(1, V + 1):
                s = 4 * u * a * v - 1
                if (-u * pow(a, -1, s)) % s != (-4 * u * u * v) % s:
                    bad += 1
    return bad


def main(N):
    print("(1) -u a^{-1} ≡ -4u^2 v (mod 4uav-1) の不一致数:", check_residue_identity())
    PMAX = 5000
    spf = spf_fast(max(N, N // 4 + PMAX))
    isprime = lambda m: m >= 2 and spf[m] == m
    p3 = [p for p in range(3, PMAX) if p % 4 == 3 and isprime(p)]
    ns = [n for n in range(25, N + 1, 24) if isprime(n)]
    worst_nr, worst_all = (0, 0, 0.0), (0, 0, 0.0)
    exact_first = 0
    no_nr = []  # P_NR に PMAX 未満の成功 shift が無い n
    hist = {}
    for n in ns:
        L2 = math.log(n) ** 2
        pmin_all = None
        pmin_nr = None
        for p in p3:
            K = (n + p) // 4
            ok, exact = encounter(K, p, spf)
            if not ok:
                continue
            if pmin_all is None:
                pmin_all = p
            if pow(n, (p - 1) // 2, p) == p - 1:
                pmin_nr = p
                exact_first += exact
                break
        if pmin_nr is None:
            no_nr.append((n, pmin_all))
            continue
        hist[pmin_nr] = hist.get(pmin_nr, 0) + 1
        if n > 10**5 and pmin_nr / L2 > worst_nr[2]:
            worst_nr = (n, pmin_nr, pmin_nr / L2)
        if n > 10**5 and pmin_all / L2 > worst_all[2]:
            worst_all = (n, pmin_all, pmin_all / L2)
    print(f"(2) n ≤ {N}, n ≡ 1 (24) 素数: {len(ns)} 個")
    print(f"    P_NR に p<{PMAX} の成功 shift が無い n: {no_nr[:10]} (計 {len(no_nr)})  ※(n, 全 p での最小 shift)")
    print(f"    以下 n > 10^5 での最悪値")
    print(f"    P_NR 内の最小 shift: 最悪 n={worst_nr[0]}, p_min={worst_nr[1]}, p_min/log^2 n={worst_nr[2]:.3f}")
    print(f"    全 p≡3(4) での最小 shift: 最悪 n={worst_all[0]}, p_min={worst_all[1]}, /log^2 n={worst_all[2]:.3f}")
    print(f"    最小 P_NR shift が d1+d2=p (a=1, j=1) でも捕まる割合: {exact_first/(len(ns)-len(no_nr)):.3f}")
    top = sorted(hist.items())
    print("    p_min の分布 (先頭):", top[:12], " 最大:", top[-1])


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000)
