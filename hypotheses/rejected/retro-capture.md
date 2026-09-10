# Retro-capture / 同時残余の各層で escape ≤ 2

- status: rejected / explicit arithmetic counterexample
- source: [2026-09-10 反例と独立検証](../../updates/2026-09-10-retro-capture-counterexample.md)

旧命題: hard prime `p` が層 `(d,e)` で失敗し、最小 odd-character escape が
3以上なら、`d'<d` の層で成功する。

反例は素数 `p=4570564671121≡1 (mod 840)`。
`d≤8` の全17層に失敗する一方、`(7,7)` の escape は4。
`p+28=103·1783·4651·5351` の素因子剰余は法28で `(19,19,3,3)`。
`3³=-1`、`19=3⁻¹` なので、odd character は全4素因子を kernel 外に送る。
実際の約数集合は `-1` を含まない。

全先行層の因数分解と検証コードは上の更新に収録。
`python3 -B code/retro_capture.py` は標準ライブラリだけで証明書を検査する。
この素数自身には層 `(9,27)` から ES 解が得られる。

より大きい定数での上界、正の割合の低escape層、平均型の上界は今回反証していない。
