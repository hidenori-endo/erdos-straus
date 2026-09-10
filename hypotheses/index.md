# 数学的仮説の一覧

## Live / usable

- [同時残余の平均 escape](live/average-escape.md): D=8,9で平均2未満、D=10では法10080の72合同類中67類で平均2未満を計算機支援証明。全予算への一様化は未証。

- [Type II bound](live/typeII-bound.md): p >= 11k - 36。会話内では無条件結果として扱う。
- [Type I H bound](live/typeI-H-bound.md): H = d(b-a)^2 >= 22 と上側k bound。
- [Unique Peak candidate](live/unique-peak-candidate.md): 本リポジトリ内で保留している未検証候補。
- [Global branch-covering problem](live/global-branch-covering.md): 全admissible shiftでType I/II targetを逃れられないことを示す本命課題。
- [Adaptive shift and character saturation](live/adaptive-shift-and-character-saturation.md): thin stateから強制因子・QR saturation・target captureへ進む適応的 route。
- [Character annihilation criterion](live/character-annihilation-criterion.md): mandatory seed と exact center の local 分類は全域で完了し、正しい箱で 30 組。
- [QR-support 十分性](live/qr-support-sufficiency.md): `C_k` の全素因子が p-QR なら shift k は miss する（証明済み）。
- [k=35 pure-support 定理](live/k35-pure-support-theorem.md): `h=121,361` で miss ⇔ pure。E=2 帰着の 78 case で証明済み。09-01 の棄却は箱の誤りで撤回。
- [seed-kernel necessity](live/seed-kernel-necessity.md): annihilate するなら `⟨seed⟩ = ker χ`。商群と187有限 configurationで全域証明。
- [k=11 の seed 15 補題](live/k11-seed15-lemma.md): `k=11` の class 分割を mandatory seed から説明する（証明済み）。
- [Prime-or-complement factor lemma](live/prime-or-complement-factor-lemma.md): fab miss が避ける二つの prime residue を与える初等補題。
- [External shift log-squared conjecture](live/external-shift-log-squared-conjecture.md): detector 後の full-box hit に `q≲(log p)^2` を予想。
- [Small-fab sieve dimension](live/fab-sieve-dimension.md): 小さい fab pair の forbidden residue を sieve へ束ねる計画。
- [Adaptive external-NR factor forcing](live/adaptive-external-nr-factor-forcing.md): induced shift の known-factor box が hit するという未証 conjecture。
- [最小 hit shift bound](live/min-hit-shift-bound.md): exact box の最小 hit shift は `p<10^9` の全 hard prime で `k ≤ 107`。
- [恒等式層の階層 (定理 3)](live/layer-hierarchy.md): 層 `(d,e)` は「`p+4e` が `mod 4d` の指定剰余類に約数を持つか」と同値（証明済み）。
- [証拠複雑度 cert(p)](live/certificate-complexity.md): `cert = min_k max(k, d(e))` は `p<10^9` で 395 以下、幾何平均 17.2。`D=1` 層は恒等式として証明済み。

## Rejected / discontinued

- [Finite fab cover](rejected/finite-fab-cover.md)
- [Affine-target descent](rejected/affine-target-descent.md)
- [Primitive cycle / defect](rejected/primitive-cycle-defect.md)
- [Factor-rich injection](rejected/factor-rich-injection.md)
- [Fixed-fraction H reduction](rejected/fixed-fraction-H-reduction.md)
- [q=23 to q=27/31 fixed route](rejected/q23-to-27-31-fixed-route.md)
- [External-NR cycle monotone descent](rejected/external-nr-cycle-monotone-descent.md)
- [Bounded aligned-shield rank](rejected/bounded-aligned-shield-rank.md)
- [Large defect contradiction](rejected/large-defect-contradiction.md)
- [Target-position correlation](rejected/target-position-correlation.md)
- [Quotient transport / persistence-impossible route](rejected/quotient-transport-persistence.md)
- [Retro-capture / 同時残余の各層で escape ≤ 2](rejected/retro-capture.md): `p=4570564671121` は D=8 まで全失敗し、層 (7,7) で escape 4。算術的反例で棄却。

各ファイルには、状態、主張、根拠、関連ターンを記載する。棄却は「元の着想が何も役立たない」という意味ではなく、単独の証明routeとして成立しないという意味である。
