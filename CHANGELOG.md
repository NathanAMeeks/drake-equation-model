# Changelog

## 2026-12-07 (weekly refresh)

Weekly data refresh. **No model inputs changed, so no scenario was re-run and the headline is unchanged** (v9 radio-or-better median 72.7; baseline 1.02e-4; stone-age-or-greater 2.40e4).
- NASA Exoplanet Archive `pscomppars` re-pulled 7 Dec 2026: 6,476 confirmed planets (was 6,473 on 30 Nov). `hz_archive.py`, `esi.py` and `superhab.py` re-run; HZ-rocky counts (23 conservative / 37 optimistic), the ESI lists and the superhabitable screen are unchanged (only `hz_counts.json` totals moved: conservative HZ any size 185 → 186, optimistic 279 → 281, HZ giants 118 → 119 conservative / 160 → 161 optimistic).
- SETI: queue empty, no scan this week.
- Literature check (astro-ph/JWST, Gaia, SETI, archaeology, ancient DNA, animal tool use, extinction rates, societal collapse) found nothing applied this week. Noted as candidates only: Gaia DR4 (released 2 Dec 2026; ~9,600 exoplanet candidates, mostly astrometric giants) could later refresh star-fraction and HZ-giant inputs; TOI-1685 b JWST NIRISS transmission null (arXiv:2611.35331) rules out only an H-rich primary atmosphere, so it does not fit the thermal-emission estimand of the `m_flares` bound; SETI Institute ATA anti-solar-point campaign flagged 25 narrowband candidates awaiting re-observation (not detections).
- README rebuilt with `tools/build_readme.py`; MANIFEST rows for the two changed data files updated. Model by Nathan A. Meeks.

## 2026-11-30

**v9 becomes the headline** (radio-or-better median **72.7**, was 73.5). Literature baseline **1.02e-4** (was 1.03e-4). Stone-age-or-greater median **2.40e4** (was 2.43e4). 10–90% radio-or-better: 0.0726 – 4.05e4; P(<1) 0.223. Paired median shift vs v5: **+0.305 dex**. Details: [`rigor/v9_jwst.md`](rigor/v9_jwst.md). Audit: **PASS**.

The headline/baseline scenarios stay `nathan_headline_ocean_linked_v8` / `baseline_ocean_linked_v8`. The only model change is **m_flares** [MEASURED]: `f_m_flares` high 0.39 → 0.28 (0 of 6 JWST thermal-emission nulls → 0 of 9; binomial 95% upper `1-0.05^(1/9)` rounded to two decimals). Added LTT 1445 A b (Ih et al., arXiv:2611.17300, unreviewed 12 Nov 2026 preprint: no substantial atmosphere), GJ 3929 b (Xue+2025, doi:10.3847/2041-8213/ae2098), and GJ 1132 b (Xue+2024, ApJL 973 L8). Mapping of this hot-planet analogue to HZ planets remains ASSUMED.

Large sample arrays stay out of git (releases). Model by Nathan A. Meeks.

## 2026-11-30 (morning weekly refresh)

Weekly data refresh. **No model inputs changed, so no scenario was re-run and the headline is unchanged** (v8 radio-or-better median 73.5; baseline 1.03e-4; stone-age-or-greater 2.43e4).
- NASA Exoplanet Archive `pscomppars` re-pulled 30 Nov 2026: 6,473 confirmed planets (was 6,464 at the 9 Nov pull; 6,451 on 2 Nov). `hz_archive.py`, `esi.py` and `superhab.py` re-run; HZ-rocky counts (23 conservative / 37 optimistic), the ESI lists and the superhabitable screen are unchanged (only `hz_counts.json` totals and discovery-method counts moved).
- SETI: queue empty, no scan this week.
- Literature check (astro-ph, JWST Rocky Worlds, SETI/Breakthrough Listen, archaeology, ancient DNA, extinction rates) found nothing applied this week. Noted as a candidate only: JWST Rocky Worlds DDT finds no substantial atmosphere on LTT 1445 A b (arXiv:2611.17300, preprint, Nov 2026), a possible 7th null for the `m_flares` bound (OAT effect of that feature was ~0 dex).
- README rebuilt with `tools/build_readme.py`; MANIFEST rows for the two changed data files updated. Model by Nathan A. Meeks.

## 2026-11-09

**v8 becomes the headline** (radio-or-better median **73.5**, was 32.2). Literature baseline **1.03e-4** (was 7.75e-5). Stone-age-or-greater median **2.43e4** (was 1.57e4). 10–90% radio-or-better: 0.073 – 4.08e4; P(<1) 0.222. Paired median shift vs v5: **+0.309 dex**. Details: [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md) §11, [`rigor/v8.json`](rigor/v8.json), [`rigor/v8_audit_fixes.md`](rigor/v8_audit_fixes.md). Audit re-check: **PASS**.

Headline / baseline scenarios: `nathan_headline_ocean_linked_v8` / `baseline_ocean_linked_v8` (inherit v5; nine switchable `v8:` features). `v8_none` reproduces v5 bit-for-bit.

**Features (tags in `params.yaml` `v8` block)**
- **land** [MODELED]: replaces `f_land_and_ocean` with (1 − f_ocean_world_gk) × f_not_flooded U(0.32,1) × f_unbalanced_productivity U(0.33,0.5) (FGK); M path uses not-flooded × productivity. Sources: Boley et al. 2025 ApJ (arXiv:2510.24854) §IV.3.2 full topography set; Höning & Spohn 2023. OAT +0.394 dex.
- **recovery** [MODELED]: `t_recovery_gyr` fixed 10 Myr → loguniform 0.1–10 Myr (Lyson 2019 local … Kirchner & Weil 2000 global). OAT +0.117 dex.
- **eta_earth** [MEASURED]: ne_K 0.16–1.50; ne_G high → 1.50 (Bryson+2021 ±1σ). OAT +0.024 dex.
- **ne_m** [MEASURED]: ne_M 0.05–0.351 (Gillis, Cloutier & Pass 2026 conservative 95% upper). OAT ~0.
- **m_flares** [MEASURED]: f_m_flares high 0.53 → 0.39 (0 of 6 JWST). OAT ~0.
- **pt_best**: f_plate_tectonics best 0.17 → 0.29 (Skemer+2025); best only, MC unchanged.
- **thick** [MEASURED]: U(0.49,0.67) on planet production before thick_end_gyr (Zink+2023 non-metallicity). OAT −0.081 dex.
- **glacial** [MEASURED rate / MODELED effect]: regress-only agri→lithic at 1/U(10–30 kyr) (PAGES 2016; Richerson+2001). OAT −0.053 dex.
- **impacts** [MEASURED rate / MODELED threshold]: stage hazard loguniform 1e-8…2e-6 /yr on agricultural+ (Harris & Chodas 2021). OAT −0.005 dex.

**Dropped after audit:** `q_regress` Seshat 0/9 binomial floor (was +0.20 dex). `stage_q_regress` stays at v5 U(0,1) [GUESS].

**Audit fixes (from FAIL → PASS):** f_not_flooded U(0.76,1) → U(0.32,1); q_regress removed; t_recovery retagged [MODELED]; ne_M high 0.41 → 0.351; Tyrrell estimand mismatch disclosed (sensitivity-only).

**Sensitivity (on top of post-fix v8):** env-paced hard steps median **71.1**; Tyrrell replacing plate tectonics × large moon **150**; Tyrrell replacing large moon only **14.8**.

Large sample arrays stay out of git (releases). Model by Nathan A. Meeks.

## 2026-11-02

Weekly data refresh and SETI scan. **No model inputs changed, so no scenario was re-run and the headline is unchanged** (radio-or-better median 32.2; baseline 7.75e-5; stone-age-or-greater 1.57e4 / 0.0403).
- NASA Exoplanet Archive `pscomppars` re-pulled 2 Nov 2026: 6,451 confirmed planets (was 6,445). `hz_archive.py`, `esi.py` and `superhab.py` re-run; HZ-rocky counts (23 conservative / 37 optimistic), the ESI lists and the superhabitable screen are unchanged (`superhab.json` differs only in the order of two tied entries).
- SETI: processed the last queued job, the 3I/ATLAS GBT X-band node (blc20, scans 0061-0066, coarse channel 34, 12273.93-12276.86 MHz). 6 hits at S/N > 10 and 170 at S/N > 5; **0 filter-3 events at either threshold**. The dominant hit is a non-drifting 12275.000000 MHz line present in ON and OFF scans (terrestrial/instrumental). Three single-ON filter-2 hits at S/N 5.2-6.0 are consistent with noise. No injection test this run. No detection is claimed; see `seti/scan_log.md`. The queue is now empty.
- Literature check (astro-ph, JWST, SETI, archaeology, genetics) found nothing that tightens a model parameter this week.
- README rebuilt with `tools/build_readme.py`. Model by Nathan A. Meeks.

## 2026-10-30

**No-probe (Fermi) side analysis**, added as `rigor/v6_probe.py`, `rigor/v6_probe.json`, `rigor/v6_probe.png` and `rigor/v6b_probe.png`, with section 10 of [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md). **The headline is unchanged** (radio-or-better median 32.2). This is conditioning shown as a sweep; it is not applied to the model.
- Each saved v5 draw is re-evaluated to get its history. Every civilization that ever reached the spacefaring stage (dead ones included) sends a probe wave that reaches the Sun after a sourced crossing time (Hart 1975; Nicholson & Forgan 2013). Draws are weighted by P(no probe found) = exp(-f_send x f_det x arrivals still alive).
- f_send and f_det are [GUESS] and only swept (1e-4 to 1). The searched regions come from Freitas & Valdes (1980), Valdes & Freitas (1983) and Haqq-Misra & Kopparapu (2012).
- Probe lifetime per parking location comes from sources: impacts from the Grun et al. (1985) meteoroid flux, cross-checked against Brown et al. (2002) and the lunar cratering record (Speyerer et al. 2016), plus published orbit-stability studies (Earth-Moon L4/L5, Earth and Mars and Jupiter Trojans, main belt). Every location gives a lifetime of 1e2 to 2e7 yr. The searched Earth-Moon Lagrange points empty within about a century, so finding nothing there barely moves the headline: median 5.8 even at f_send x f_det = 1.
- **Correction:** the earlier guessed 1e6-yr lifetime variant overcounted, because it evaluated the decay at each 20 Myr bin centre. The exponential is now integrated exactly inside each bin. At f_send x f_det = 1e-3, the headline median for that variant is 1.44, not the 0.25-23 reported before.
- The README gains a short "No-probe (Fermi) side analysis" section.

## 2026-10-28

Headline changed to **radio-or-better civilizations alive now** (radio-capable + spacefaring), from the new data-anchored v5 scenarios `nathan_headline_ocean_linked_v5` and `baseline_ocean_linked_v5` (1e5 draws each). Stone-age-or-greater tool users are kept as the secondary number. Details: section 9 of [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md), `rigor/v5.json`, `rigor/v5_radio.png`.

| | headline v5 | baseline v5 |
|---|---|---|
| Radio-or-better now, median (10–90%) | 32.2 (0.016 – 5.09e4) | 7.75e-5 (4.54e-9 – 1.1) |
| P(radio-or-better < 1) | 0.29 | 0.90 |
| Stone-age-or-greater now, median | 1.57e4 | 0.0403 |

- **Removed** the guess-based v4 variables (fossil fuel/ores, phosphorus, climate thermostat, subsurface/rogue worlds, interstellar expansion). Their code paths remain but are off in v5; the exploratory v4 results are kept in `rigor/v4.json` for reference.
- **Kept** four new variables, each anchored to data: metallicity-dependent rocky-planet occurrence (Wang & Fischer 2015; Hayden+2015), galactic-habitable-zone exposure with radial migration (Frankel+2018), oxygen timing (lag anchored to the charcoal record, applied to the **land path only**), and post-extinction recovery time (Kirchner & Weil 2000).
- The oxygen gate is no longer applied to the ocean path (`o2_land_only: true`), which removes a double count.
- The older [GUESS]-tagged factors (e.g. the `links:` correlation strengths) remain in the model and are tagged as such in `params.yaml` and the README provenance table.
- `params.yaml`: `headline_scenario` and `literature_baseline` now point at the v5 scenarios, which are added to `scenarios_to_run` with a per-scenario `n_samples: 100000` (supported in `drake_model.py`). `analyze.py` reads `N_radio_capable` directly so the v5 gates are included in the radio-or-better count.

## 2026-10-26

Rigor work plus two new features. No headline scenario changed: the existing scenarios draw exactly as before (new inputs use separate random streams), so the medians in `results/results.json` are unchanged. Details and all numbers are in [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md).

**Rigor checks (`rigor/`)**
- Evidence tags [MEASURED]/[MODELED]/[GUESS] on params.yaml entries, with a tag column in the README provenance table.
- Guaranteed interval bounds (python-flint/Arb), tightened with an exact hypoexponential CDF, a sharper occupancy floor and branch-and-bound. For example, the `nathan_headline_ocean` minimum rises from 2.01e-53 to 2.52e-47 (`bounds.json`, `bounds_v2.json`).
- Held-out tests, an ESI leakage check, and a first-order Sobol ranking.
- Linked inputs: a `links:` block (Gaussian copula, all strengths [GUESS]) and scenarios `*_ocean_linked`.
- P-boxes with a 90% coverage interval, binding factors per tail, and Sobol QMC with a control variate plus a pick-freeze cache (`qmc.json`).
- An independent re-implementation, `rigor/check.py`, which does not import drake_model and matches N_now to within 1e-11 relative error.

**New features (paired variants `nathan_headline_ocean_*` / `baseline_ocean_*`: `_mult`, `_moons`, `_ab`)**
- Star multiplicity cut: habitable worlds only in single or binary systems; `f_hab_triple_plus` [GUESS] lets a small fraction of triple+ systems through. Triple+ fractions per M/K/G/F come from Offner+2023 PPVII Table 1 (incl. Winters+2019) and Raghavan+2010. Paired median change −0.04 dex.
- Multi-moon civilisations around HZ giants: `n_hab_moons_per_giant` [MODELED; Solar System, Cilibrasi+2018]; `p_second_civ`, `p_dominance` and `tech_accel` [GUESS]. New outputs: `N_now_multi_civ`, `multi_civ_share`, `N_civ_now` and `N_radio_capable`. Paired median change +0.006 dex, with 3.4% (headline_ocean) and 7.2% (baseline_ocean) of N in multi-civilisation systems.
- `drake_model.py`: `inherit:` for variant scenarios and `independent_params2` (its own random stream).
- `requirements.txt`: python-flint, mpmath and scipy (needed by the rigor scripts).

## 2026-10-18

Ocean-intelligence path. Adds paired `*_ocean` scenarios so tool-using intelligence is not required to arise on land. Land-parent medians are unchanged from 2026-10-14; the new scenarios share every non-ocean draw with their parent (separate RNG stream).

**Model / parameter changes**
- Split land vs ocean: `f_land_and_ocean` and `f_m_water` apply only to the land path; ocean-dominated worlds use `f_ocean_world_gk` (FGK, uniform 0.5–1; Simpson 2017) and `f_ocean_world_m` (M, uniform 0.21–0.56; Tian & Ida 2015, Luque & Pallé 2022), each capped at 1 − (land-path fraction).
- New ASSUMED multipliers: `f_ocean_fecundity` (loguniform 0.01–1) and `p_ocean_to_industrial` (loguniform 1e-4–0.3; fire/metallurgy barrier: Lingam, Balbi & Mahajan 2023; Balbi & Frank 2024). Ocean lineages that fail the industrial gate stay pre-industrial.
- New scenarios: `nathan_headline_ocean` (parent `nathan_headline`) and `baseline_ocean` (parent `baseline`). Tool-use step unchanged (octopus/dolphin already in `n_tool_origins`).
- Artifacts: `results/ocean_comparison.png`, best/hist/tornado for both ocean scenarios, `tools/ocean_chart.py`, README ocean section + provenance rows, updated `params.yaml` / `drake_model.py` / `results.json` / `results_summary.md`.

**Medians N_now (10–90%, width in dex), land parent → ocean variant**
- nathan_headline → nathan_headline_ocean: 2.39e3 (12.8–3.55e5, 4.44) → 2.82e4 (294–1.62e6, 3.74)
- baseline → baseline_ocean: 3.57e-3 (8.58e-7–11.1, 7.11) → 4.13e-2 (1.45e-5–83.9, 6.76)
- radio-capable, headline → ocean: 38.8 (0.0197–4.81e4) → 61.1 (0.0361–6.35e4)
- radio-capable, baseline → ocean: 5.34e-5 (3.09e-9–0.863) → 8.81e-5 (5.34e-9–1.25)

Ocean path raises total stone-age-or-greater worlds ~12× but only modestly raises radio-capable counts, because most ocean lineages stall before industry.

## 2026-10-14

Weekly update (also covers the interrupted 12 Oct run). All 11 scenarios rerun at n = 200,000. "Old" = published 2026-10-06 values.

**Parameter changes (old -> new, source)**
- `hard_steps.abiogenesis.earth_gya`: 3.9 -> 4.2 Ga. Moody et al. 2024, Nat. Ecol. Evol. (LUCA ~4.2 Ga, 95% CI 4.09-4.33 Ga); life must predate LUCA.
- `multipliers.f_m_flares` upper bound: 1.0 -> 0.53. 0 of 4 M-dwarf rocky planets tested by thermal emission show a thick atmosphere: TRAPPIST-1 b (Greene+2023), TRAPPIST-1 c (Zieba+2023; Gillon+2025 phase curves), LHS 3844 b (Kreidberg+2019), GJ 1252 b (Crossfield+2022). The 95% binomial upper limit is 0.53. These planets are hotter than the HZ, so the mapping is ASSUMED.
- `params.r_ster0_per_gyr` low end (12 Oct): 1e-3 -> 1e-5. Barnes et al. 2026 MNRAS 552 (EAGLE: CCSN extinction ~1e-5/Gyr, GRB ~1e-6/Gyr for a Milky-Way analogue). This also covers galactic-orbit / spiral-arm supernova and GRB exposure.
- `f_m_habitable`: redefined to exclude pre-main-sequence water loss, which is now in `f_m_water`. The bracket is unchanged and still ASSUMED.

**New multipliers**
- `f_m_water` (M only): loguniform 0.01-0.1. Tian & Ida 2015 Nat. Geosci. find Earth-like water contents 10-100x rarer around M dwarfs; Luque & Palle 2022 Science find a water-world population.
- `f_rocky_composition` (FGK): uniform 0.6-1.0. Brewer & Fischer 2016 ApJ 831, 20 find ~60% of stars with Earth-like Mg/Si. Putirka & Xu 2021 report exotic white-dwarf mantles. Mapping ASSUMED. Fixed at 1 in `similarity_weighted_no_rare_earth`.
- `f_co_ratio` (FGK): uniform 0.9987-1.0. Brewer & Fischer 2016 find <0.13% carbon-rich stars. Negligible effect.

**Considered, not changed (no usable quantitative constraint)**
- `f_land_and_ocean` (FGK): unchanged.
- `f_plate_tectonics`: unchanged. Unterborn+2022 stagnant-lid degassing lifetimes are noted.
- `l_stone_yr`, `m_recurrence`, `stage_q_regress`: unchanged.
- Eukaryogenesis and GOE dates: unchanged.
- Dynamo lifetime: not added (no population fraction published).
- Biosignature results: no likelihood update. Mars Cheyava Falls (Hurowitz+2025) is only a *potential* biosignature, and there is no robust exoplanet detection or meaningful null sample yet.

**Medians N_now (10-90%, width in dex), old -> new**
- nathan_headline: 2.79e3 (13.8-4.36e5, 4.50) -> 2.39e3 (12.8-3.55e5, 4.44)
- baseline: 2.04e-3 (4.33e-7-7.99, 7.27) -> 3.57e-3 (8.58e-7-11.1, 7.11)
- radio-capable, headline: 45.5 (0.0228-5.80e4, 6.40) -> 38.8 (0.0197-4.81e4, 6.39)
- radio-capable, baseline: 3.01e-5 (1.56e-9-0.595, 8.58) -> 5.34e-5 (3.09e-9-0.863, 8.45)
- nathan_headline_no_superhab: 2.61e3 -> 2.21e3
- nathan_headline_no_tooluse: 719 -> 622
- baseline_no_exomoons: 1.61e-3 -> 2.95e-3

**Data and SETI**
- NASA Exoplanet Archive re-pulled 12 and 14 Oct: 6,445 confirmed planets; HZ-rocky 23/37.
- SETI jobs processed: blc24 cc27 (HI line, 12 Oct) and blc21 cc18 (2008-2011 MHz, 14 Oct). blc21 cc18 gave 0 filter-3 events; the only hit is a 2010.000 MHz line that is also present in the OFF scans (RFI). See the caveats in `seti/scan_log.md`.

## 2026-10-06 — Literature refresh of weakly sourced inputs, source-provenance table, first SETI scan log
Each change below is old → new, with its source. Ranges for every other input are unchanged.
- **`r_sn_per_gyr`** (core-collapse supernovae per Gyr within the lethal distance): fixed 1.5 (Gehrels et al. 2003, 8 pc) → log-uniform 0.11–3.6, best 2.5. Quintana, Wright & Martínez García 2025, MNRAS 538, 1367 (Gaia-based census of OB stars within 1 kpc) give a 20-pc rate of 2.0 (+0.9/−0.3) per Gyr with an upper progenitor-mass limit and 2.5 (+1.1/−0.3) without one (https://arxiv.org/abs/2503.08286). Thomas & Yelland 2023, ApJ 950, 41 put the lethal distance near 20 pc (https://iopscience.iop.org/article/10.3847/1538-4357/accf8a). The low end, 0.11, is the 20-pc rate scaled to 8 pc by volume.
- **`p_bigfive_kills_toolusers`**: log-uniform 0.1–1 (ASSUMED) → 0.16–1. The low end is the smallest Big-Five marine species loss (Frasnian, 16–20%; Stanley 2016, PNAS 113, E6325, https://www.pnas.org/doi/10.1073/pnas.1613094113). Genus losses of 22–57% (Bambach et al. 2004, tabulated in McGhee et al. 2013, https://people.ucsc.edu/~mclapham/papers/McGheeEtAl2013.pdf) fall inside the range. The upper end stays at 1 because large terrestrial lineages fared worse; all non-avian dinosaurs were lost.
- **K-dwarf habitable window `star_classes.K.th_gyr`**: log-uniform 8–30, best 15 (ASSUMED) → 16.0–41.4, best 21.9. These are continuously-habitable-zone durations for K0–K5 from Cuntz & Guinan 2016, ApJ 827, 79, Table 2 (https://iopscience.iop.org/article/10.3847/0004-637X/827/1/79).
- **F-star habitable window `star_classes.F.th_gyr`**: log-uniform 1.5–5.0, best 2.7 (ASSUMED) → 1.4–5.0, best 2.8, from the same table (F0–F8). It is consistent with main-sequence lifetimes of 2.6–4.3 Gyr for 1.2–1.5 M☉ (Sato et al. 2014, https://arxiv.org/abs/1312.7431).
- **F-star η⊕ low end `star_classes.F.ne`**: 0.03 (ASSUMED) → 0.039. This is the G-class low end (0.10) × the Kepler F/G small-planet occurrence ratio 0.26/0.67 from Kunimoto & Matthews 2020, AJ 159, 248 (https://arxiv.org/abs/2004.05296).
- **Star fractions from the Gaia-EDR3 10-pc census** (Reylé et al. 2021, A&A 650, A201, https://arxiv.org/abs/2104.14972):
  - `star_classes.M.f_star` low end 0.749 → 0.737;
  - `star_classes.G.f_star` high end 0.050 → 0.056;
  - v1 `f_m` low end 0.75 → 0.737.
  The K, F and `f_gk` ranges already contain the Gaia values; only the source was added.
- **Sources added, values unchanged:**
  - Xiang & Rix 2022 (Nature) for `disk_start_gyr` and `t_metal_gyr`;
  - Günther et al. 2020 (AJ 159, 60; TESS flare rates) for `f_m_flares` and `f_k_activity`;
  - Falótico et al. 2019 (capuchin stone tools ≥3,000 yr) and Hu et al. 2023 (Science; the ~930–813 ka bottleneck) for `l_stone_yr` and `n_tool_origins`;
  - Kemp 2019 and Scheffer et al. 2023 (PNAS; collapse of regional polities) for `stage_h_agri_per_yr`;
  - Breakthrough Listen prevalence limits (Price et al. 2020; Wlodarczyk-Sroka et al. 2020) for `stage_h_radio_per_yr`. These limits sit far above the model's radio-capable fraction, so they do not constrain it.
- **Still ASSUMED** (no usable quantitative data found; the reasons are in `params.yaml`):
  - star and planet inputs: `f_m_habitable`, `t_metal_gyr`, `f_exomoon_habitable`, F-star `n_giant_hz`;
  - hazards and recurrence: `r_ster0_per_gyr`, `r_self_per_gyr`, `p_lethal_astro`, `m_recurrence`;
  - stellar-activity penalties: `f_m_flares`, `f_k_activity`, `f_f_uv`;
  - civilisation stages: `stage_h_agri_per_yr`, `stage_h_ind_per_yr`, `stage_q_regress`;
  - headline and static-model extras: `f_superhab`, `superhab_boost`, `f_stone`.
  The following are partly ASSUMED:
  - `f_exomoon_host` and the M-dwarf HZ-giant low end;
  - the stage advance-time ranges;
  - the mapping in `n_tool_origins`.
- **New README section "Source provenance"** (`tools/provenance.py`), which classifies every sourced variable as literature-sourced (54), literature + ASSUMED element (10), user-supplied (4) or ASSUMED (17).
- **Re-ran all 11 scenarios** from the same seed (2e5 samples each; `user_inputs` 5e5). Old → new medians:
  - **headline `nathan_headline` 2.63e+03 → 2.79e+03**; literature **`baseline` 0.00179 → 0.00204**;
  - radio-capable worlds: headline 42.9 → 45.5, baseline 2.65e-05 → 3.01e-05;
  - `nathan_headline_no_superhab` 2.46e+03 → 2.61e+03; `nathan_headline_no_tooluse` 678 → 719; `baseline_no_exomoons` 0.00143 → 0.00161;
  - v1 scenarios moved by less than 1%: `snyder_beattie_priors` 5.51e-21 → 5.45e-21, `user_inputs` 9.93e-05 → 9.90e-05, `user_fast_intelligence` 571 → 569, `similarity_weighted` 895 → 888, `similarity_weighted_no_rare_earth` 1.90e+07 → 1.89e+07, `earth_random_draw` 157 → 156.
  - The K-dwarf share of the headline mean rose from 63% to 65%, mainly because of the longer K habitable window. Charts and `results/results_summary.md` were regenerated.
- **SETI scan log (new, `seti/`).** This is a feasibility pass on Breakthrough Listen public data: the 3I/ATLAS Green Bank cadence (L band, scans 0013–0018, compute node blc23, one ~2.9-MHz coarse channel at 1618.65–1621.58 MHz pulled from each of the six files by HTTP range requests, ≈0.9 GB).
  - turboSETI (max drift ±4 Hz/s) found 438 hits at S/N > 10 and 828 at S/N > 5.
  - turboSETI ON-OFF filtering left one filter-3 event at each threshold. Both have drift rates that disagree between the ON scans, and similar features appear in the OFF scans, so they are almost certainly RFI.
  - A synthetic drifting tone injected into the ON scans was recovered as a filter-3 event.
  - **No detection is claimed.** Details are in `seti/scan_log.md`. `seti/scan.py` and `seti/queue.json` give a reusable queue for weekly runs, with 3 jobs pending.
  - The Voyager-1 test file could not be used. The Berkeley server that hosts it was unreachable from the run machine, and the mirrored copy has only 2 time integrations.
- README rebuilt with `tools/build_readme.py`. Model by Nathan A. Meeks.

## 2026-10-05 — Data refresh: NASA Exoplanet Archive re-pulled, no change
- Re-ran `tools/fetch_data.py` on 5 Oct 2026 (`pscomppars` and the 22 Schulze-Makuch+2020 KOI rows from `cumulative`). Both files are byte-identical to the 1 Oct 2026 pull; the Archive's most recent weekly update is still 1 Oct 2026.
- Re-ran `hz_archive.py`, `esi.py` and `superhab.py`; all derived files in `data/` are unchanged. 6,375 confirmed planets; HZ rocky planets (R < 1.8 R⊕) 23 conservative / 37 optimistic (26 / 41 with Teff clamped to 2600 K); mean ESI 0.849 conservative / 0.865 optimistic; 7 K-hosted HZ planets with R < 2 R⊕, none meeting all superhabitability criteria.
- No model inputs changed, so the scenarios were not re-run and the results are unchanged: headline (`nathan_headline`) median 2.63e+03, literature `baseline` median 0.00179. A 2e5-sample reproducibility re-run of both from the same seed matched the published numbers.
- README rebuilt with `tools/build_readme.py`; the Archive inputs line now records the re-pull date. Model by Nathan A. Meeks.

## 2026-10-02 — Multi-spectral and multiphase breakdowns, suggested by a friend of Nathan's
- **Multi-spectral (v2 model):** N is broken down by host star type **M, K, G, F**. Each type has its own star fraction (RECONS 10-pc census vs Kroupa IMF), η⊕, habitable window, HZ giants for exomoons (Hill et al. 2018), activity/UV/tidal penalties (new `f_k_activity` and `f_f_uv` multipliers; M-dwarf penalties kept), and similarity weight (per-type Archive ESI lists). The superhabitability boost now applies to K hosts only (`f_superhab` rescaled to a fraction of K planets). Config: `star_classes:` in `params.yaml`; a scenario opts in with `multispectral: true`.
- **Multiphase (v2 model):** civilisations move through stages (lithic → agricultural → industrial → radio-capable → spacefaring). Each stage has an advance time anchored on Earth's history, plus a collapse hazard (radio and spacefaring use Sandberg, Drexler & Ord 2018's L prior). A share of collapses regresses one stage and can recur. Config: `multiphase:`; opt in with `multiphase: true`.
- Re-ran `nathan_headline`, `nathan_headline_no_superhab`, `nathan_headline_no_tooluse`, `baseline` and `baseline_no_exomoons` with v2 (2e5 samples each). Headline median now 2.63e+03 (v1: 3.18e+03); literature baseline 0.00179 (v1: 0.00238). Radio-capable N (radio + spacefaring): headline median 42.9, baseline 2.65e-05. All other scenarios are unchanged v1 runs. The v1 results are kept in `results/v1_results.json`.
- New charts: `results/spectral_breakdown.png` and `results/stage_breakdown.png`. `esi.py` now writes per-host-type ESI lists and top planets. README rebuilt with `tools/build_readme.py`, using the new `tools/v2_sections.py`.

## 2026-10-02 — first public release
- Time-aware extended Drake model (`drake_model.py`): disk star-formation history, G/K vs M hosts, Rare-Earth multipliers, habitable exomoons, five evolutionary hard steps, extinction/sterilisation hazards, recurrence of tool use, N(t) over 13.8 Gyr.
- Scenarios: literature `baseline` (Snyder-Beattie-style Earth-timing update), `baseline_no_exomoons`, `snyder_beattie_priors`, `user_inputs`, `user_fast_intelligence`, `similarity_weighted` (+ `_no_rare_earth`), `earth_random_draw`, classic static Sandberg-Drexler-Ord comparison.
- **Headline: `nathan_headline`** = similarity-weighted (ESI^1, conservative HZ, Earth timeline typical) + superhabitability boost (Schulze-Makuch, Heller & Guinan 2020 criteria; 1-3x ASSUMED) + cross-lineage tool use (animals->tools step fast/repeatable, 3-7 independent origins). Sensitivity runs `nathan_headline_no_superhab`, `nathan_headline_no_tooluse`.
- NASA Exoplanet Archive analysis (pscomppars, 1 Oct 2026): HZ rocky counts (`hz_archive.py`), Earth Similarity Index (`esi.py`), superhabitability screen (`superhab.py`).
- Species-per-tool-world factor from Smithsonian Human Origins date spans; spacing (equal-cube side, nearest-neighbour distance) for a ~7.9e12 ly^3 disk.
- Charts: per-scenario histograms and tornado plots, all-scenario comparison, ESI distribution.
