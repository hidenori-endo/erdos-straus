# 2026-11-30 双線形 parity breaking の検討: 固定 p の解は dyadic box ごとに O(1)

## 結論

- 「全ての p に解がある」こと (T1) は、双線形和や等分布の方法では原理的に届かない（ヒューリスティックな議論、§3）。
  - 固定した p に対する Type II の解は、(b,e) の dyadic box 1 個あたり O(1) 個しかない（数値で確認）。
  - 二乗根相殺を理想的に仮定しても、各 box の誤差項は主項と同じ大きさになる。
- 壁は parity barrier ではなく、**解の個数が polylog しかない**ことにある。ES の witness は素数である必要がないので、素数検出の parity 障壁はそもそも中心問題ではない。
- 双線形の手法が効くのは、例外集合の大きさ (T2) の側である。この方向には外部の新しいプレプリントがある (§4)。

## 1. 1 変数化（`code/bilinear_count.py` で検証済み）

Type II の j=1 部分は、次の 3 つの互いに同値な条件で書ける。

~~~
p = 4bwe - b - e          (b,w,e ≥ 1)
⇔ 4be | p + b + e          (gcd(b,e)=1)
⇔ ∃ s ≡ 3 (mod 4):  r := (-p) mod s  が  4r | s+1     (r=b, s=4bw-1, e=(p+b)/s)
~~~

このとき解は次の形で復元できる。

~~~
4/p = 1/(bwe) + 1/(bwp) + 1/(wep)
~~~

二つの見方がある。

- **shift 側**: e を固定すると、単一の整数 p+e の約数 b が剰余類 `-(p+e) mod 4e` に入るかどうかの問題になる。これは既存の exact placement の見方である。
- **modulus 側**: s を動かすと、固定した p を多数の法 s で割った剰余の分布の問題になる。

modulus 側では、s が滑らかに動く変数に見える。しかし和の順序を交換すると、結局は shift 側の単一整数の問題に戻る。p = 4bwe - b - e は (b,e) について対称なので、どちらの見方を取っても「自由に平均を取れる変数」は残らない。

## 2. 数値（p ≤ 2·10^5、p ≡ 1 (mod 24) の 2,212 個）

| 量 | 値 |
|---|---|
| j=1 Type II の解を持たない p | 7 個（409, 577, 5569, 9601, 23929, 83449, 102001）。これらは Type I か j>1 で解ける |
| 解の個数 N(p) の平均 | 17.3。N/log²p の平均は 0.138 |
| dyadic box (b∼2^i, e∼2^j) 1 個あたりの解の個数の最大 | 6 |

~~~sh
uv run --with numpy python -B code/bilinear_count.py 200000
~~~

## 3. 双線形和では T1 に届かない理由（ヒューリスティック）

box b∼B, e∼E の中の解の個数は `Σ_{b,e} 1[4be | p+b+e]` である。

- 期待値は `Σ 1/(4be) ≈ (log 2)²/4·(局所因子)` で、box の大きさに依らず O(1) にとどまる。
- 判定式 `w = (p+b+e)/(be)` が整数になることを見るには、指数和の周波数を h ≲ BE、つまり完全な解像度まで取る必要がある。
- Poisson 双対を取っても長さが縮まない（self-dual な点にある）。そのため (b,e) と h の両方で二乗根相殺を仮定しても、誤差は主項と同じ大きさになる。
- 全体の主項は ≈ 0.14 (log p)² で、誤差も box 数 ~ (log p)² の分だけ足し合わさる。主項が勝つ余地はない。

成功した前例と比べると、違いは主項の大きさにある。

| 問題 | 主項 | 誤差 | 結果 |
|---|---|---|---|
| 短区間の素数 (BHP) | 区間長 / log | べき乗の節約 | 双線形和で parity を破れる |
| 最小非剰余 (GRH の下) | x/2（線形） | √x·log q | x ~ log² q で勝つ |
| idoneal 数、Ramanujan の三元形式 x²+y²+10z² | 類数 ~ √n | cusp 形式の係数 | Siegel の定理か GRH で有限例外 |
| **ES の固定 p** | **~(log p)²** | **box ごとに O(1)** | **勝てない** |

既存の external-NR ルート（[(log p)² 予想](../hypotheses/live/external-shift-log-squared-conjecture.md)）も、同じ表で説明できる。

- 指標の部分は「q が非剰余」という密度 1/2 の事象で、最小非剰余と同じ型に属する。GRH や Chebotarev で扱える。
- placement の部分は成功確率が ~τ/q で減衰していく事象で、ES の固定 p と同じ型に属する。

## 4. 外部の進捗（2026-11-30 のウェブ調査。ほぼ abstract か一部の精読のみ）

| 文献 | 内容 | 本リポジトリとの関係 |
|---|---|---|
| Dahan, arXiv:2611.08717 (2026-11-05) | 例外集合を Vaughan の exp(-c(log N)^{2/3}) から exp(-c(log N)^{5/7}) に改善と主張（無条件）。半合成の witness s=pq≡-1 (mod 12ua) と Bombieri–Vinogradov を使う。Hypothesis T は Kloosterman 和の仮説ではなく、小さい非剰余 shift で各点の Type II 解があるという仮説で、条件付き有限性にだけ使われる（[訂正の詳細](2026-11-30-dahan-hypothesis-t.md)） | T2 の双線形ルートそのもの。素数の witness だけでは τ₃ 障壁で指数 2/3 に頭打ち、という指摘は §3 の「素数は不要」と同じ向き |
| Dahan, arXiv:2608.24035 | 深さ J を固定した篩の例外は ≪ N/(log N)^{1+A(J)/2}。固定 shift c=7 では無条件に ≍N/(log N)^{3/2} 個が失敗する | [固定予算の篩](2026-09-10-involution-support-sieve.md) と直接比較できる |
| B. Jones (X 投稿, 2026-11-28) | n=p² の最初の分母 offset J(p²) は有界でない。Linnik の定理から、無限に多くの p で J ≫ log p。Jacobi 記号による障害で先行候補を一括して除き、合同式で解を作る。Lean で検証 | [最小 hit shift](2026-09-04-transport-verdict-and-min-hit-shift.md) の下界側。(log p)² 予想と矛盾しない |
| openai/math 003 | 全 Dirichlet L 関数で Re s>7/8 に零点がなく、Siegel 零点もないと主張 | 主張通りなら、Linnik や最小素数の定数が実効的になる。§3 の指標の部分が強くなる |
| openai/math 012, 021, 007 | 連続整数 n, n+1 の最大素因数の独立性、Jacobsthal 関数の二乗上界、二点 Chowla | [06. consecutive integers](../topics/06_cross-shift-and-consecutive-integers.md) の統計的な裏付けに使える。いずれも平均型の主張で、T1 には効かない |
| openai/math 025 | 短いエジプト分数（O(log log b) 項） | 本文に Erdős–Straus への言及はない（pdftotext + grep で確認） |
| Alpöge の GRH（Lean、2026-11-20） | Lean FRO などのチェッカーは通過したと報道されている。人間による理解はまだ | GRH 条件付きの補題を無条件化できる可能性がある。ただし §3 の placement の壁は変わらない |

## 次の候補

1. **T1 の残差を構造的に閉じる**: placement の失敗を、有限群の配置の不可能性として排除する。character atlas の方向を継続する。
2. **T2 に寄与する**: Dahan の Hypothesis T を、`4be | p+b+e` の対称形から見直す。対称性による和の交換で、Kloosterman の部分を短くできるかを確認する。
3. **GRH が定理になった場合の書き換え**: external-NR の指標の部分を、無条件の補題として書き直す。
