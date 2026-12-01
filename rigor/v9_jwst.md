# v9 local: JWST f_m_flares cap, 0 of 9 (LTT 1445 A b + GJ 3929 b + GJ 1132 b)

Published 2026-11-30 (America/Phoenix) as the new headline after Audit PASS and Nathan's push approval.

## Papers (verified, not invented)

- **LTT 1445 A b.** Ih, Jegug; Kanodia, Shubham; Wogan, Nicholas; et al., 18 authors. *JWST Rocky Worlds DDT Observations of LTT 1445 A b and c in Secondary Eclipse Using MIRI/F1500W.* arXiv:2611.17300v1 [astro-ph.EP], submitted 12 Nov 2026. Comments: "Submitted to AAS Journals, comments welcome." Unreviewed preprint. https://arxiv.org/abs/2611.17300. Abstract: planet b has no substantial atmosphere (CO2 <0.6 mbar, surface pressure ≲0.1 bar). Planet c is poorly constrained and is not counted.
- **GJ 1132 b.** Xue, Qiao; Bean, Jacob L.; Zhang, Michael; et al. 2024, *JWST Thermal Emission of the Terrestrial Exoplanet GJ 1132b,* ApJL 973, L8, doi:10.3847/2041-8213/ad72e9, arXiv:2408.13340, published 13 Sep 2024. One JWST MIRI/LRS 5–12 μm secondary eclipse. The authors "conclude that GJ 1132b likely does not have a significant atmosphere," ruling out Earth-thickness (P ∼ 1 bar) atmospheres with at least 1% H2O, atmospheres of any modeled thickness (10^{-4}–10^2 bar) with at least 1% CO2, and thick Venus-like atmospheres (P ≳ 100 bar) with at least 1 ppm CO2 or H2O.
- **GJ 3929 b.** Xue, Qiao; Zhang, Michael; Coy, Brandon P.; et al. 2025, *The JWST Rocky Worlds DDT Program reveals GJ 3929b to likely be a bare rock,* arXiv:2508.12516 (submitted 17 Aug 2025), doi:10.3847/2041-8213/ae2098. Two JWST MIRI 15 μm (F1500W) secondary eclipses. "These results rule out CO2-rich atmospheres thicker than 100 mbar at >3σ, suggesting that GJ 3929b has lost any significant secondary atmosphere." This is a 2025 paper, not a 2024 one; Xue+2024 is the GJ 1132 b MIRI/LRS emission paper above.

No planet is counted twice. LTT 1445 A b is distinct from LTT 3780 b (already in the v8 six). The earlier Wachiraphan et al. 2025 (AJ 169 311) LRS paper on LTT 1445 A b is the archival spectrum combined into Ih et al., not a second null.

## Cap rule (same as v8)

0 of n hot rocky M-dwarf planets with thermal-emission tests show a thick atmosphere; binomial 95% upper bound `1-0.05^(1/n)`, rounded to two decimals; mapping to HZ planets remains ASSUMED; tag `[MEASURED]`.

- n=6 (v8 published): `1-0.05^(1/6) = 0.39303777…` → **0.39**. The six: TRAPPIST-1 b, TRAPPIST-1 c, LHS 3844 b, GJ 1252 b, TOI-1468 b (Hot Rocks II, A&A 2025), LTT 3780 b (Hot Rocks IV, AJ 2025).
- n=7 (earlier today, LTT 1445 A b only): `1-0.05^(1/7) = 0.34816366…` → **0.35**.
- n=9 (this run, also GJ 1132 b and GJ 3929 b): `1-0.05^(1/9) = 0.28312884…` → **0.28**.

## Run

Same seed and sample count as v8: `run.seed` 20261001, `n_samples` 100000, scenarios `nathan_headline_ocean_linked_v8` and `baseline_ocean_linked_v8`. Samples in `results/v9_jwst/`. Regenerated v5 draws at the same seed **exactly match** the v5 radio/stone/ESS numbers in `rigor/v8.json`, so paired dex vs v5 is valid. `f_m_flares` support on the n=9 draws is [0.0300007, 0.279996] (headline) and [0.0300004, 0.279998] (baseline), inside log-uniform [0.03, 0.28].

## Results

Displayed with the same rounding as the published v8 headline (exact values in parentheses).

| | v8 (n=6, published) | v9 n=7 (LTT 1445 A b only) | v9 n=9 (this run) |
|---|---|---|---|
| `f_m_flares` high | 0.39 | 0.35 | **0.28** |
| Radio-or-better median | 73.5 (73.496) | 73.3 (73.263) | **72.7** (72.709) |
| Radio 10–90% | 0.073 – 4.08e4 | 0.073 – 4.07e4 | **0.0726 – 4.05e4** (0.07261 – 4.045e4) |
| P(radio < 1) | 0.222 (0.22207) | 0.222 (0.22226) | **0.223** (0.22262) |
| Stone-age-or-greater median | 2.43e4 (24253) | 2.42e4 (24172) | **2.40e4** (23978) |
| Literature baseline median | 1.03e-4 (1.02607e-4) | 1.03e-4 (1.02597e-4) | **1.02e-4** (exact/linear weighted median 1.01602e-4; sample estimate, analyze.py log-space interpolation, 1.01545e-4) |
| Paired dex vs v5 (radio median of per-draw shift) | +0.309 (0.309056) | +0.308 (0.307798) | **+0.305** (0.304998) |

Baseline 10–90% for n=9 is 8.13e-9 – 0.855 (v8: 8.17e-9 – 0.864); baseline P(<1) 0.90527 (v8: 0.90504); baseline paired dex vs v5 +0.0753 (v8: +0.0816). Unpaired shift of the headline radio median vs published v8 is −0.0047 dex, still a small move, consistent with v8's one-at-a-time result that `m_flares` barely moved the headline.

## check.py

`rigor/check.py` still does not implement v8 feature code (the known non-blocking gap). Default ocean sample files were missing, so check.py was run on a fresh n=2000 draw of `nathan_headline_ocean` and `baseline_ocean` (seed 20261001, NSUB=1000). **PASS**: max relative N error 2.25e-12 and 5.26e-12; 0 draws with rel err > 1e-6; no support violations; no samples outside bounds. Published `rigor/check.json` was left unchanged.

## Files

- `params.yaml` — `v8.features.m_flares` override only: high 0.39 → 0.28, source updated to 0 of 9, tagged `[MEASURED]`, cites the unreviewed Ih et al. preprint and the two Xue MIRI emission papers.
- `rigor/v9_jwst.md` — this note (replaces the earlier local `rigor/v9_ltt1445.md`).
- `results/v9_jwst/` — n=9 headline/baseline samples, regenerated v5 samples, and a local check log. Large sample arrays stay out of git.
Audit nits fixed here: displayed radio p10 is 0.0726 (the model's `.3g` format); the literature-baseline display 1.02e-4 is unchanged, with both the exact linear weighted median (1.01602e-4) and the official sample estimate (1.01545e-4) noted.
