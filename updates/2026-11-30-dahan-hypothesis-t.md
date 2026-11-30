# 2026-11-30 Dahan の Hypothesis T と (b,e) 対称性: Kloosterman 和は短くならない

ラベルの意味:
- **[文献]**: 論文からの引用・要約
- **[証明済み]**: このメモの中で証明した
- **[数値]**: `code/dahan_hypothesis_t_check.py` で確認した
- **[推測]**: 証明していない見通し

## 結論

1. **Hypothesis T は Kloosterman 和を抑える仮説ではない。** [文献]
   - 中身は、小さい非剰余素数 shift p ≤ (log n)^A で Type II の divisor encounter `-1 ∈ D((n+p)/4) mod p` が起きる、という各点ごとの正値性仮説である。
   - 使われるのは条件付き有限性 (Thm 9.14(c)) だけである。
   - 主結果の指数 5/7 (Thm 7.12) と、E2small 上の指数 1−o(1) (Cor 6.12) は無条件と主張されている。どちらの証明も T を使わず、§8 / §9.1 の双線形 Kloosterman・toric の部分も使わない。
   - §8 / §9.1 は恒等式と停留位相の記録にとどまり、どの上界にも入っていない (§8.2(b) で著者自身が「decay estimate は主張しない」と書いている)。
   - したがって、[前回のメモ](2026-11-30-bilinear-parity-assessment.md) §4 の「双線形 Kloosterman の部分は Hypothesis T を条件とする」は不正確である (既存ファイルは編集しない方針なので、ここで訂正する)。
2. **本リポジトリの言葉に直すと、T は「shift ≤ (log n)^A、非剰余に制限した (log p)² 予想」になる。** [証明済み]
   - j=1 の Type II `4be | n+b+e` は、Dahan の Type II で shift `c=b+e`、`K_c=bwe` (d1=b, d2=e, (171) の a=1) とした特別な場合である。
   - T は各点型 (T1) の主張である。[前回のメモ](2026-11-30-bilinear-parity-assessment.md) の「固定した n では box ごとに O(1) 個しか解がない」という壁がそのまま当てはまる。
3. **(b,e) の入れ替えも、相互法則 `ā/b + b̄/a ≡ 1/(ab)` も、使い道がない。** [証明済み] + [推測]
   - 1 個の witness が定める剰余類は `-u·a⁻¹ ≡ -4u²v (mod 4uav-1)` という逆元を含まない明示式で、相互法則は自明な形に退化する。
   - Kloosterman 分数が現れるのは、k 個の witness の CRT 合成 (Bonferroni の |F| ≥ 2 の項) だけである。そこでは同じ大きさの法を入れ替えるだけになる (self-dual) ので、和は短くならない。
   - 5/7 を律速しているのは個々の法の大きさではなく、k 重の積の法の大きさ (k·log Z ≤ ½ log N) である。complement への切り替え (Hooley 型) は効かない。
4. **Dahan §7 (指数 5/7) を精読した範囲では、致命的な誤りは見つからなかった。**
   - 指摘できるのは 2 点である。
     - 誤差の扱いが粗い。
     - (§4.2 の通り) Q ≤ exp(c√t) という制約が不要に強い。
   - この制約は Linnik–Gallagher 型の各点下界に置き換えられる見込みがある。そうすれば同じ枠組みで指数は **3/4** まで上がる [推測]。3/4 はこの枠組みの自然な上限でもある (§5)。
   - §3–6 (1−o(1) on E2small) は検証していない (未確認)。

## 1. 文献の主張 (arXiv:2611.08717v1, 2026-11-05) [文献]

本文は `pdftotext -layout` で得た。保存先は scratchpad の `dahan/p1.txt`、companion は `p2.txt`。

### 1.1 主定理

**Theorem 7.12 (unconditional):**

> Choosing Q = exp((c3/2) t^{1/2}) and t = log Z = η (log N log log N)^{2/7} with η > 0 a sufficiently small absolute constant, there exists an absolute constant c′ > 0 such that, for all N ≥ 3: |E(N)| ≪ N exp(−c′ (log N)^{5/7}/(log log N)^{2/7}).

- Thm 7.11 は Q = exp(t^{1/3}) で指数 7/10 を与える。
- Cor 6.12 は E2small(N;J(N)) ≪_κ N exp(−(1/40960+o(1)) log N/((log log N)(log log log N)^κ)) を与える。
  - E2small は「少なくとも P/4 個の (u,a) で first-stage divisor sheet が |Σ_{I1}(an+u)| ≤ φ(4ua)^{ε1} となる」構造的部分集合である。例外集合の全体ではない。

### 1.2 無条件と条件付きの区別

abstract の該当部分:

> These main-term estimates do not by themselves imply positivity of the divisor-encounter count: the Transversal Hypothesis T and the signed spectral error targets (C17) and (C76) remain open, and conditional finiteness holds only beyond a threshold N∗ supplied by that hypothesis, which is not determined by the ambient factorial volume calculation.

| 結果 | 区分 | T を使うか |
|---|---|---|
| Thm 7.11 / 7.12 (7/10, 5/7 on E(N)) | 無条件と主張 | 使わない (§7 は BV・Bonferroni・CRT のみ) |
| Thm 6.10 / Cor 6.12 (E2cert, E2small) | 無条件と主張 | 使わない |
| Prop 8.1 / 8.2, Thm 9.1–9.3 (双線形・Kloosterman・toric・Farey L²) | 恒等式と、仮定付きの停留位相公式 | 使わない。どの上界にも入らない |
| Thm 9.14(c) (有限性) | **条件付き** | T か、shift ごとの十分条件のどちらか |

### 1.3 Hypothesis T の原文 (Thm 9.7(b))

> Define Hypothesis T (Transversal Spectral Positivity): there exists a fixed constant A > 5 such that for every sufficiently large prime n ≡ 1 (mod 24), there exists at least one shift p ∈ P_NR(n) ∩ [1, (log n)^A] such that K_p = (n + p)/4 satisfies
>   Σ_{χ ∈ Ĝ_p^- \ {ψ0}} |μ̂_p(χ)|² < 1 + Σ_{ψ ∈ Ĝ_p^+ \ {χ0}} |μ̂_p(ψ)|².   (146)
> By (128), inequality (146) is equivalent to φ(p) μ̃_p(−1) > 0, … Then Hypothesis T implies that −1 mod p ∈ supp(μ̃_p) ⊆ D(K_p), so the global Type II exceptional set … (and hence E) is finite.

記号の定義:
- P_NR(n) = {p ≡ 3 (mod 4) 素数 : (p/n) = −1}。
- μ_p = ∗_{q | K_p} (½δ_1 + ½δ_{q mod p}) は (Z/pZ)^× 上の Bernoulli 積測度で、μ̃_p = μ_p ∗ μ_p^∨ である。
- supp μ̃_p = D(rad K_p) = {∏ q_i^{ε_i}, ε_i ∈ {−1,0,1}} である。
- 恒等式 (128) は φ(p) μ̃_p(−1) = 1 + Σ_{even} |μ̂|² − Σ_{odd} |μ̂|² である。

Remark 9.8 (原文の要約):
1. T は閾値 N_T を数値で指定しない。
2. A > 5 は定式化の選択であって、定理から導かれたものではない。
3. K_p の大きな素因数が shift ごとに互いに素であることから、位相 tuple の統計的独立は従わない。

### 1.4 その他の未解決目標 (Appendix A.7)

> (C17)  E(n; n^θ) ≥ −(κ0 θ − δ) log n
>
> (C76)  E_j^{sf} ≥ −o(log H/(log log n)^{3/2})
>
> Neither (C17), nor (C76), nor the Transversal Hypothesis T is implied by the unconditional main-term lower bounds (134) and (187)…

どちらも encounter 数 (式 (129) の型) の奇指標部分にあたる誤差の符号付き下界である。指標和であって、Kloosterman 和ではない。

### 1.5 companion (arXiv:2608.24035) の設定

- E_2(N;J) は、互いに素な u,a ≤ J のどれについても、an+u が s ≡ −1 (mod 4ua) となる約数を持たないような、n ≡ 1 (mod 24) の素数 n の集合である。
- 固定 J に対して |E_2(N;J)| ≪_J N/(log N)^{1+A(J)/2} が成り立つ。
- 素数の witness だけを使う large sieve は τ3 障壁によって指数 2/3 で頭打ちになる。2611 の abstract はこれを [1] の結果として引いている。

## 2. 本リポジトリの記法との対応 [証明済み]

- Dahan の Type II 条件 (Thm 9.14(b) の (171)) は `K_p = (n+p)/4 = αuv`、`u ≡ −v (mod p)`、`a = (u+v)/p` である。
- 本リポジトリの j=1 は `n + b + e = 4bwe` で、`c := b+e` と置く。
  - n ≡ 1 (mod 4) なので c ≡ 3 (mod 4) が自動的に従い、`K_c = bwe`、`(u,v,α,a) = (b,e,w,1)` となる。
  - つまり **j=1 ⇔ Dahan の a=1**、一般の j ⇔ 一般の a である。
- Hypothesis T を本リポジトリの言葉で書くと次のようになる。
  - shift は素数 p ≤ (log n)^A、p ≡ 3 (mod 4) で、さらに (p/n) = −1 という制限が付く。
  - その p について、(n+p)/4 の約数 d1, d2 で p | d1+d2 となるものがある。
- Thm 2.4(b) により、Type II は (αc/n) = −1 を満たす。
  - P_NR への制限は α が平方剰余の解 (α=1 を含む) だけを見ることにあたる。
  - 剰余 shift にある解 (α が非剰余) は捨てられる。

## 3. 対称性・相互法則で Kloosterman 和を短くできるか

### 3.1 単一 witness: 相互法則は退化している [証明済み]

s = 4uav − 1 とすると a·(4uv) ≡ 1 (mod s) なので、ā ≡ 4uv となり、

~~~
witness 類:  n ≡ −u ā ≡ −4u²v   (mod 4uav − 1)
本リポジトリの j=1:  n ≡ −b   (mod 4bw − 1),   cofactor e = (n+b)/s
~~~

となる。

- 剰余は (u,a,v) の多項式で書け、逆元を含まない。Dahan (110) の部分分数分解 `(n+4u²v)/(4uav−1) = u/a + (an+u)/(a(4uav−1))` は、相互法則 `ā/s + s̄/a ≡ 1/(as)` で s̄ ≡ −1 (mod a) としたものに一致する。
- したがって `Σ_s ψ((N+4u²v)/s)` 型の和に現れる位相は滑らかな関数で、van der Corput / 停留位相で扱う対象になる。Kloosterman の構造はない。
- 数値でも確認した ([数値] u,a,v ≤ 30 で不一致 0)。

### 3.2 complement への切り替え (Hooley 型) [証明済み]

`n = e·s − b` (s = 4bw−1) は、b と e を入れ替えると `n = b·s' − e` (s' = 4ew−1) とも書ける。

- s·s' = 16bew² − 4w(b+e) + 1 ≈ 4nw なので、`min(s, s') ≤ 2√(nw) + O(1)` が成り立つ。
- つまり j=1 の witness は、常に法 ≲ √(nw) の側で検出できる。

それでも効かない理由は 2 つある。

- **§7 の篩 (T2) では効かない。** witness の法は Z = e^t、t ≍ (log N)^{2/7} で、もともと √N よりずっと小さい。律速しているのは個々の法ではなく、Bonferroni の k 重積 `s_F = ∏_{α∈F} s_α ≤ Z^k` である (Prop 7.5 の誤差 `(K+1)^k ≤ N^{1/2}`)。
- **Hypothesis T でも効かない。** T の領域では c = b+e ≤ (log n)^A なので b, e ≤ polylog となり、s ≈ n/e と s' ≈ n/b はどちらも n/polylog の大きさになる。入れ替えても短い側は生まれない。T の各 shift で問われているのは「固定した整数 (n+c)/4 の約数の配置」であり、前回のメモの「box ごとに O(1)」の壁がそのまま残る。

### 3.3 Kloosterman 分数が実際に現れる場所と、必要になる評価 [証明済み] + [推測]

|F| = 2 の Bonferroni 項 (s1, s2 は互いに素、r_i = −4u_i²v_i) は次のように書ける。

~~~
#{n ≤ N : n ≡ r1 (s1), n ≡ r2 (s2)} = N/(s1 s2) − ψ((N − r_F)/(s1 s2)) + ψ(−r_F/(s1 s2)),
r_F = r1 + s1·((r2 − r1)·s̄1 mod s2),
e(h r_F/(s1 s2)) = e(h r1/(s1 s2)) · e(h (r2 − r1) s̄1 / s2).
~~~

ここで相互法則 `s̄1/s2 + s̄2/s1 ≡ 1/(s1 s2)` を使うと、`e(h c s̄1/s2) = e(−h c s̄2/s1)·e(h c/(s1 s2))` となる。

- これは s1 と s2 の役割を入れ替えるだけである。どちらも ~Z の大きさなので長さは変わらない (self-dual)。[証明済み]
- |F| = 2 の項は s_F ≤ Z² ≪ N なので、各項 O(1) の誤差で足りる。DFI 型の評価は不要である。

5/7 を超えるには k ≍ L ≍ t^{5/2} (Bonferroni の次数 = witness の平均個数のオーダー) とし、さらに s_F ≈ Z^k > N の範囲で次の評価が要る。

~~~
Σ_{|F|=k} Σ_{h≠0} (1/h) ∏_{α∈F} e( h r_α · \overline{(s_F/s_α)} / s_α )  =  o(N e^{−L})
~~~

- 項の数は K^k ≫ N である。k 重線形の Kloosterman 分数和で、k → ∞ のときにほぼ平方根の相殺が必要になる。
- 既知の結果で届くものはない。
  - Weil は単一の完全和にしか使えない。
  - DFI (1997) の双線形 Kloosterman 分数は、2 変数で冪乗の節約を与える。
  - Bettin–Chandee は 3 重線形までである。
  - Kerr–Shparlinski 系の多重線形の結果は、固定した有限個の変数についてのものである。
- 内容としては、n ≤ N 上の witness 個数 W(n) の k 次 moment が、水準 > 1 で CRT モデルに従うという主張になる。[推測]
  - 類似の ω_{(Z^{.9},Z]}(n) では、n ≤ N が持てる素因数は log N/(0.9 log Z) 個までなので、この主張は**偽**になる。
  - Dahan の W(n) は (u,a) ごとに別の整数 an+u を見ているので、この単純な反例はそのままは当てはまらない。それでも、証明の手掛かりは無い。

**判定: (b,e) 対称性・相互法則・complement への切り替えは、T にも 5/7 の改良にも効かない。** 効かない理由は「入れ替えた後も長さが変わらない (self-dual)」と「律速は k 重積の法」の 2 点である。

## 4. Dahan §7 の検証

### 4.1 確認した論理の鎖 (各ステップを本文で追った)

1. **Lemma 7.2:** pq ≡ −1 (mod 12ua) かつ pq | an+u なら、4/n = 1/(3uvd) + 1/(3avnd) + 1/(3avnu) (v=(pq+1)/(12ua), d=(an+u)/(pq))。[証明済み] 展開すると (an+u+d)/(3uavnd) = 12uavd/(3uavnd) で一致する。
2. **Prop 7.3:** p ∈ (Z^{9/10},Z] を固定すると、(u,a) は ua′ − u′a ≡ 0 (mod p) と |ua′−u′a| < Z^{1/4} から決まる。q は q ≡ q′ (mod 12ua) と q < 12U² から決まる。よって J_p ∈ {0,1} である。b = n mod M_small を条件にすると、J_p は (n mod p) の関数になり独立になる。[証明済み] 正しい。
3. **Lemma 7.4 / Prop 7.5:** 1_{w=0} ≤ B_k(w) ≤ 1_{w=0} + C(w,k+1) (k は偶数) と、E[C(W,k+1)|b] ≤ μ(b)^{k+1}/(k+1)! を使う。CRT モデルから [1,N] への移行は、各 I_F について N/(24 s_F) + O(1) が厳密に成り立つことによる。b の分布が [1,N] で等分布である必要はない。[証明済み] 正しい。
4. **Thm 7.10:** μ(b) ≤ H ≍ t² M_Q である。μ(b) < L となるのは W_b = Σ_{r|b, y<r≤Q} 1/r > ½ のときに限られ、その確率は ≤ e·exp(−y/4) = e·exp(−t⁶/4) ≪ e^{−L} である。[証明済み] 指数モーメントの議論は正しい。
5. **パラメータ:** L ≍ t² log Q/log t、log K ≤ (1+o(1))t、k ≍ L、kt ≤ ½ log N。Q = exp(c t^{1/2}) とすると L ≍ t^{5/2}/log t となり、指数 5/7 が出る。[証明済み] 算術は合っている。

### 4.2 指摘事項 (致命的ではない)

- **(a) Q の制約が過剰。**
  - (101) では Σ_q Σ_{(u,a): ab+u≡0 (q)} E(u,a) を、条件 `ab+u≡0 (mod q)` を捨てて Q·Σ E(u,a) で抑えている。そのため Q ≤ exp((c3/2)√t) が必要になる。
  - BV ではなく、Linnik–Gallagher 型の各点下界を使えばこの制約は外れる [推測]。各点下界とは「例外的な法の倍数を除いて、x ≥ m^C なら π(x; m, r) ≫ x/(φ(m) log x)」という形のもので、Gallagher 1970 / Iwaniec–Kowalski §18 にある (定理番号は未確認)。
  - 具体的には、V = Z^{1/(2C)} と小さく取って 12ua ≤ Z^{9/(10C)} とする。こうすると S(u,a,q) ≥ c/φ(12ua) がすべての (u,a) で各点で成り立ち、誤差項 (101) そのものが消える。
  - その後は Q = Z^δ (δ 小、q < U/D0 を満たす範囲) まで取れて、M_Q ≍ δt/log t、L ≍ t³/log t となる。kt ≍ t⁴/log t ≤ ½ log N から、**|E(N)| ≪ N exp(−c (log N)^{3/4}/(log log N)^{1/4})** が見込まれる。
  - 確かめるべき点が残っている。
    - (C) と (D) の誤差評価が q ≤ Z^δ でも成り立つか。q の公差での調和和には q ≤ U/D0 が必要である。
    - Gallagher の定理を正確に引用すること。
- **(b) 細かい不正確。**
  - Prop 7.7 の Σ τ(m)²/φ(m) ≪ (log X)^5 は、正しくは (log X)^4 である。上界としては無害。
  - BV の Siegel 零点除外版の引用先 ([21] Chap. 24/28, Maynard Prop 9.2) は大まかだが、内容は標準的である。
- **(c) 構造上の注意。**
  - 5/7 は τ3 を超える新しい解析的入力ではなく、組合せ的な枠組みの改善である。粗い q を witness に足して質量を t² から t² log Q/log t に増やし、法の増分は log Q ≪ t に抑えている。
  - abstract の「resolve the obstructions」は大げさだが、主張そのものは保たれている。

### 4.3 §9 の条件付き有限性

- Thm 9.14(c) は「T、または shift ごとの十分条件が N∗ 以上で成り立つ」という仮定の下での有限性である。著者自身も、N∗ は与えられず (10^17, N∗] の検証も無いと明記している。
- (169) の ambient factorial volume `≤ (p−3)/(4k!)` は、障害の「錐の測度」を上から抑えるだけである。encounter が実際に起きるかどうかは何も言わない (著者は Remark 9.8 と A.7 でこれを認めている)。
- 誤りではないが、無条件の内容は「T の定式化」までで止まっている。

## 5. 枠組みの上限 [推測]

Bonferroni + CRT の枠組みでは、witness の平均個数を L = t^α (t = log Z) とすると、k ≍ L と kt ≲ log N から指数は α/(α+1) になる。

| witness 系 | α | 指数 |
|---|---|---|
| 素数 s のみ (Vaughan / Paper I) | 2 | 2/3 |
| s = pq, q ≤ exp(c√t) (Dahan Thm 7.12) | 5/2 | 5/7 |
| s = pq, q ≤ Z^δ (§4.2(a) の改良) | 3 | 3/4 |
| 合成数 s を全部使う (独立性が取れたと仮定) | 3 | 3/4 |

- Type II の witness は u, a, s の 3 つの対数スケールを持つ。質量 Σ 1/(uas) が t³ を超えないので、α ≤ 3 となる。
- 3/4 を超えるには、Bonferroni の移行コスト kt を下げるしかない (§3.3 の水準 > 1 問題)。または Type I と Type II を合わせて質量の指数を上げる方法も考えられるが、こちらも α=3 程度と見込まれる。

## 6. 数値確認 [数値]

~~~sh
uv run --with numpy python -B code/dahan_hypothesis_t_check.py 2000000   # 約 1 秒
~~~

n ≤ 2·10^6、n ≡ 1 (mod 24) の素数 18,507 個で調べた。

| 量 | 値 |
|---|---|
| `-u a⁻¹ ≡ -4u²v (mod 4uav-1)` の不一致 (u,a,v ≤ 30) | 0 |
| P_NR 内に成功 shift が無い n | 193, 3361, 8017 (成功するのは剰余 shift p=7,3,3 だけ)。360193 は p < 5000 では無く、最小は p=6551 ≈ (log n)^{3.45} |
| n > 10^5 での P_NR 最小 shift の最悪値 | 360193 を除くと n=460777 で p=1607、p/log² n = 9.45 |
| 剰余 shift も許した最小 shift の最悪値 (n > 10^5) | n=670849 で p=151、p/log² n = 0.84 |
| P_NR 最小 shift が d1+d2=p (a=1, j=1) で成功する割合 | 16.9% |
| P_NR 最小 shift の分布 | 7: 9328、11: 4141、23: 1915、19: 1268、… |

ここから言えること:
- P_NR への制限は重い。剰余 shift も許せば (log n)² の範囲に収まるが、P_NR に限ると (log n)^{3.5} 程度まで伸びる例がある。
- T の A > 5 という条件は、この範囲のデータとは矛盾しない。
- P_NR の制限は、Thm 9.4(b) で ψ0 = (·/p) を消すための技術的な選択である。T を弱めて「全ての p ≡ 3 (mod 4)」にしても、有限性は同じように従う。

## 7. 判定

- **Route T2 への貢献:** (b,e) 対称性・相互法則を使うルートは閉じる (§3)。代わりに、Dahan の枠組みの中で 5/7 → 3/4 という具体的な改良候補が見つかった (§4.2(a))。
- **Hypothesis T:** 各点型の仮説で、本リポジトリの external-shift [(log p)² 予想](../hypotheses/live/external-shift-log-squared-conjecture.md) を NR に制限し、A > 5 に緩めたものにあたる。Kloosterman でも双線形でもないので、前回のメモの T1 の壁の下にある。
- **Dahan の誤り:** §7 に致命的な誤りは見つからなかった。§3–6 は未確認である。

## 次の候補

1. **§4.2(a) の 3/4 改良の検証。**
   - Gallagher の定理 (IK Thm 18.x) を正確に引用する。
   - Prop 7.8 (C)(D) を q ≤ Z^δ で書き直す。
   - (u,a) を [Z^{δ1}, Z^{δ2}] に置いて定数を追う。
   - 通れば独立したメモ / 短報にできる。
2. **Type I を併用したときの質量の指数。** Dahan §7 は Type II だけを使っている。Type I の witness (n ≡ −1/(4uv)… 型) を足したとき、CRT 独立性 (大きい p で互いに素) が保てるかを確かめる。α を 3 より上げられるかは §5 の上限に関わる。
3. **T の弱化版を repo の (log p)² 予想とつなぐ。** 剰余 shift も許すと、データ上 p_min ≲ 0.84 (log n)² である。これを `hypotheses/live/external-shift-log-squared-conjecture.md` の証拠に追記する (別のセッションで、既存ファイルを編集してよい場合に)。
