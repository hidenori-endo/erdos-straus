# Quotient transport / persistence-impossible route

- status: discontinued as a heuristic / 数学的反証なし（2026-09-09訂正、旧配置を維持）
- source: 2026-09-04 の測定（[transport verdict](../../updates/2026-09-04-transport-verdict-and-min-hit-shift.md) §3）

## 主張

[09-04 adaptive external-NR note](../../updates/2026-09-04-adaptive-nr-factor-forcing.md) §5 の

> whether miss states can be transported between induced shifts in a quotient where
> persistence is impossible

を proof engine にする案。ある induced shift `k_r` での miss state を次の induced shift
`k_{r'}` へ写し、その商群の中では miss が persist できないことを示して矛盾を得る。

## 棄却理由

survivor 7,452 個 × NR rank 0..31 の miss/hit に関して、既存の測定は次を報告している:

- 生の同時 miss 相関 `joint/(m_i m_j/n)` は rank 0-1 の 1.28 が最大、離れた rank では 1.00。
- 各 `(p, rank)` の miss 確率を `(k, d(C_k²))` の 2 変数で較正した残差相関は
  **全ペアで 0.00–0.04**。
- 較正した独立モデルは「最初の 12 rank が全て miss」を 0.01 件と予測し、実測も 0 件。

この測定では、較正後の二変数相関は小さい。ただし、有限範囲の小さな二変数相関から
高次の決定的な関係や invariant の不存在は導けない。旧版の「情報は残らない」
「invariant が無い」という断定は撤回する。

## 残るもの

adaptive external-NR 構成も、輸送型論法の可能性も数学的には否定されていない。
`d(C_k²)/k` は測定された hit 率を説明する候補量である
（[min hit shift bound](../live/min-hit-shift-bound.md)）。数え上げは研究候補だが、
可能な証明の形がそれに確定したわけではない。
訂正の根拠は [09-09 監査 §6](../../updates/2026-09-09-two-primary-kernel-compression.md#6-既存資料の推論を修正する)。

再現: `code/residual_corr.cpp`, `code/transport_test.cpp`。
