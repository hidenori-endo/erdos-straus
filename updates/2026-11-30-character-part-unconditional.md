# 2026-11-30 external-NR の指標部分: 零点のない半平面からの上界と、(log p)² 予想の placement rank への帰着

## 結論

- [external shift (log p)² 予想](../hypotheses/live/external-shift-log-squared-conjecture.md) は、二つの部分に分けられる。
  - **指標部分**: M 番目の外部非剰余素数 r_M(p) がどこまで大きくなるか。
  - **placement rank** M(p): 何番目の非剰余素数で初めて hit するか（[10. adaptive external-NR](../topics/10-adaptive-external-nr.md)）。
- 指標部分は、Dirichlet L 関数に零点のない半平面 Re s>θ があれば、次の評価に従う（補題 A）。

~~~
r_M(p) ≪ M log M + (log p)^{1/(1-θ)}
~~~

  | 半平面の出所 | θ | 評価 | 状態 |
  |---|---|---|---|
  | GRH（Alpöge の Lean による証明） | 1/2 | (log p)² | 報道では Lean で検証済み。数学者による精査は未了 |
  | openai/math 003 | 7/8 | (log p)^8 | 主張のみ |
  | 現在の無条件の結果 | — | Burgess 型の p^c | 既知 |

- よって GRH が定理なら、(log p)² 予想は **placement rank が M(p) ≪ (log p)²/log log p を満たす**ことに帰着する。M(p) は有限データでは ≤ 17 である。
- 下からは、指標部分だけで r_1(p) ≫ log p が無限に多くの p で成り立つ（補題 B、無条件）。
  - これは非剰余に制限したルート（本メモの帰着や Dahan の Hypothesis T）の下界である。
  - q* そのものの下界ではない。shift は非剰余でなくても解けることがある（[Dahan T のメモ](2026-11-30-dahan-hypothesis-t.md) の数値では n=193 は剰余 shift 7 でだけ解ける）。

## 補題 A（零点のない半平面 ⇒ 非剰余素数の上界）

状態: 証明スケッチ。Bach や Lamzouri–Li–Soundararajan による GRH 下の最小非剰余評価と同じ標準的な議論。

**仮定**: χ₁=χ_{-4}、χ₂=(·/p)、χ₃=χ₁χ₂ の L 関数と ζ に、Re s>θ の零点がない。

**主張**: r ≡ 3 (mod 4) かつ (r/p)=-1 を満たす M 番目の素数 r_M(p) は、

~~~
r_M(p) ≤ C·max( M log M , (C' log p)^{1/(1-θ)} (log log p)^{1/(1-θ)} )
~~~

**スケッチ**:
1. 滑らかな重み w で次の和を取る。

~~~
S(x) = Σ Λ(n) w(n/x) (1-χ₁(n))(1-χ₂(n))/4
~~~

2. 各 ψ_w(x,χ) は、明示公式により -Σ_ρ x^ρ W(ρ) + O(log q) と書ける（W は w の Mellin 変換で、急減少する）。
3. 零点はすべて Re ρ ≤ θ にあり、Σ_ρ|W(ρ)| ≪ log q なので、次が得られる。

~~~
S(x) = x·ŵ(1)/4 + O(x^θ log p)
~~~

4. 素数べきの寄与は O(√x) にとどまる。x^{1-θ} ≫ log p かつ x/log x ≫ M なら、条件を満たす素数は M 個以上ある。

[10. adaptive external-NR](../topics/10-adaptive-external-nr.md) の構成は (r/p)=-1 だけを使い、r mod 4 は問わない。その場合は χ₁ を外せばよく、評価は同じになる。

## 補題 B（無条件の下界）

状態: 証明済み。CRT と Linnik の定理だけを使う。

p ≡ 1 (mod 8) かつ、全ての素数 r ≤ y に対して p ≡ 1 (mod r) となる素数 p を取る。

- 平方剰余の相互法則から、(r/p)=(p/r)=1 がすべての r ≤ y で成り立つ。よって r_1(p) > y となる。
- Linnik の定理から、そのような p は p ≤ (8·Π_{r≤y} r)^L = e^{O(y)} の範囲に取れる。
- したがって y ≫ log p となり、r_1(p) ≫ log p が無限に多くの p で成り立つ。

記憶に基づく補足（未確認）:
- 無条件では Graham–Ringrose により log p·logloglog p まで、GRH の下では Montgomery により log p·log log p まで改善できる。
- B. Jones（2026-11-28）の J(p²) ≫ log p も、同型の議論である。

## 数値（`code/nr_rank_bound.py`、p ≤ 10^7、p ≡ 1 (mod 24) の 82,887 個、最大値は p ≥ 10^6 で取った）

| M | max r_M(p)/log²p | 最大を与える (p, r_M) |
|---|---|---|
| 1 | 0.537 | (9,665,041, 139) |
| 4 | 1.043 | (5,454,793, 251) |
| 17 | 3.068 | (1,283,137, 607) |

M=1 は GRH 下の Bach 型評価 r_1 < 2 log²p の範囲に収まる。M が大きいときは M log M の項が支配的になる。

~~~sh
python3 -B code/nr_rank_bound.py 10000000
~~~

## 帰着（GRH を仮定、推測ではなく補題 A からの形式的帰結）

~~~
q*(p) ≤ r_{M(p)}(p) ≪ M(p) log M(p) + (log p)²
~~~

したがって次が成り立つ。

~~~
(log p)² 予想  ⇐  placement rank M(p) ≪ (log p)² / log log p
~~~

- データでは、p<10^8 の難しい素数で M(p) ≤ 17（因子をまとめると ≤ 14）。
- 一方 [双線形の検討](2026-11-30-bilinear-parity-assessment.md) §3 の見立てでは、placement の成功確率は ~τ/r で減衰する。M(p) が有界にとどまるとは期待できず、ゆっくり増える可能性が高い（推測）。

残る問題は placement rank の増え方だけになる。これは有限群の配置の問題で、[構造的 placement の検討](2026-11-30-structural-placement.md) に引き継ぐ。
