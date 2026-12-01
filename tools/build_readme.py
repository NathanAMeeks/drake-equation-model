#!/usr/bin/env python3
"""Regenerate README.md from params.yaml, results/results.json and data/*.json (run after analyze)."""
import json, os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_sections as v2
import provenance as prov
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cfg = yaml.safe_load(open("params.yaml")); S = json.load(open("results/results.json"))
E = json.load(open("data/esi_hz.json")); SH = json.load(open("data/superhab.json")); HZ = json.load(open("data/hz_counts.json"))
ARCHIVE_PULL = "re-pulled 30 Nov 2026 (up from 6,464 at the 9 Nov pull; HZ-rocky 23 conservative / 37 optimistic, ESI and superhabitable lists unchanged)"
head = cfg["run"]["headline_scenario"]; lit = cfg["run"].get("literature_baseline", "baseline")
def fmt(x):
    if x is None: return "–"
    if x == 0: return "0"
    if 1e-3 <= abs(x) < 1e5: return f"{x:.3g}"
    return f"{x:.2e}"
def rng_(s):
    d = s["dist"]
    if d == "fixed": return f"fixed {s['value']}"
    if d in ("uniform", "loguniform", "one_plus_loguniform"): return f"{d} [{s['low']}, {s['high']}]"
    if d == "normal": return f"normal {s['mean']} ± {s['sd']}"
    return d
def cell(x): return str(x).replace("|", "/").replace("\n", " ")
H, B = S[head], S[lit]; h, b = H["N_now"], B["N_now"]
L = []
L.append("# Time-aware extended Drake equation: radio-or-better civilizations in the Milky Way right now\n")
L.append("*Model by Nathan A. Meeks.* A Monte Carlo, time-resolved Drake model that counts how many worlds in the Milky Way "
         "host a **radio-or-better** civilization (radio-capable or spacefaring stage) **at the same time as us**. "
         "This is the headline metric (since 2026-10-26); the count of worlds with stone-age-or-greater tool users is kept as a secondary number.\n")
L.append("## Headline\n")
L.append("| | Nathan's headline (`%s`) | Literature baseline (`%s`) |" % (head, lit))
L.append("|---|---|---|")
hr, br = H["radio_capable"]["N_now"], B["radio_capable"]["N_now"]
L.append(f"| **Median radio-or-better civilizations now (radio + spacefaring), other than Earth — HEADLINE** | **{fmt(hr['median'])}** | **{fmt(br['median'])}** |")
L.append(f"| radio-or-better 10th–90th percentile | {fmt(hr['p10'])} – {fmt(hr['p90'])} | {fmt(br['p10'])} – {fmt(br['p90'])} |")
L.append(f"| P(radio-or-better < 1) | {hr['P_lambda_lt1']:.3f} | {br['P_lambda_lt1']:.3f} |")
L.append(f"| Median worlds with stone-age-or-greater tool users now (secondary) | {fmt(h['median'])} | {fmt(b['median'])} |")
L.append(f"| stone-age-or-greater 10th–90th percentile | {fmt(h['p10'])} – {fmt(h['p90'])} | {fmt(b['p10'])} – {fmt(b['p90'])} |")
L.append(f"| stone-age-or-greater mean; P(N < 1) | {fmt(h['mean'])}; {h['P_lambda_lt1']:.3f} | {fmt(b['mean'])}; {b['P_lambda_lt1']:.3f} |")
L.append(f"| Median tool-using species now | {fmt(H['species_now']['median'])} | {fmt(B['species_now']['median'])} |")
L.append(f"| Median worlds that ever had tool users (by now) | {fmt(H['N_ever']['median'])} | {fmt(B['N_ever']['median'])} |")
if "by_type" in H and "by_type" in B:
    top_ = lambda X: max(X["by_type"].items(), key=lambda kv: kv[1]["share_of_mean"])
    L.append(f"| Largest host-type share of N (share of mean) | {top_(H)[0]} dwarfs {100*top_(H)[1]['share_of_mean']:.0f}% | {top_(B)[0]} dwarfs {100*top_(B)[1]['share_of_mean']:.0f}% |")
hs, bs = H["spacing"]["median"], B["spacing"]["median"]
L.append(f"| Median nearest-neighbour distance at the median N | {fmt(hs['nn_median_ly'])} ly | {fmt(bs['nn_median_ly'])} ly (N<1: no neighbour expected) |")
L.append(f"| Equal-cube side at the median N (disk ≈ 7.9e12 ly³) | {fmt(hs['cube_side_ly'])} ly | {fmt(bs['cube_side_ly'])} ly |")
L.append("\n![All scenarios compared](results/comparison_scenarios.png)\n")
L.append(f"Headline histogram: [`results/hist_log10N.png`](results/hist_log10N.png) · sensitivity tornado: [`results/tornado.png`](results/tornado.png) · "
         f"literature baseline: [`hist`](results/hist_log10N_baseline.png), [`tornado`](results/tornado_baseline.png)\n")
v1p = "results/v1_results.json"
V1 = json.load(open(v1p)) if os.path.exists(v1p) else None
L.append(v2.section(S, cfg, E, head, lit, v1=V1))
L.append("## Method\n")
L.append("""**Target.** Worlds hosting a lineage that habitually makes stone tools (Lomekwi/Oldowan level) or anything more advanced, alive *now*. Radio detectability does not enter: it changes what we can detect, not N.

1. **Star formation history of the disk.** A thick-disk phase 13.0–8.5 Gyr ago (≈ half the disk mass), then an exponential thin disk normalised to today's SFR and disk mass. This replaces a constant R\\*.
2. **Habitable bodies per star**, split by host type (v2: M, K, G, F; v1 scenarios: G/K and M):
   * η⊕ from Kepler/Archive studies.
   * Rare-Earth multipliers: plate tectonics, land + ocean, large moon, Jupiter shield, binary stability, M-dwarf flares and tidal/water loss; v2 adds a K-dwarf activity/tidal penalty and an F-star UV penalty.
   * Galactic habitable zone and a metallicity ramp in time.
   * Habitable exomoons around HZ giants.
3. **Biology as hard steps:** abiogenesis → oxygenic photosynthesis → eukaryotes → complex multicellularity → stone-tool intelligence. Each step is an exponential waiting time, and their convolution competes with the host's habitable window.
4. **Duration and recurrence.** A tool-using phase ends through intrinsic lifetime, Big-Five-class extinctions, GRBs/supernovae and self-inflicted risk. It can re-evolve afterwards (an alternating renewal process). Whole-biosphere sterilisation scales with past star formation.
5. **Civilisation stages (v2).** Inside each tool-using episode: lithic → agricultural → industrial → radio-capable → spacefaring, with advance times, collapse hazards, and regression/recurrence (see the breakdown section above).
6. **Output.** N(t) on a 20-Myr grid over 13.8 Gyr. Reported: N now (total, per host type, per stage), time-averaged N, N_ever, and species = worlds × hominin-like species per tool world.

**Nathan's headline (`nathan_headline`).**
* **Similarity weighting.** Known Earth-like planets are treated as sharing Earth's evolutionary timeline as the *typical* case (each step's expected time equals Earth's observed interval), weighted by the Earth Similarity Index (Schulze-Makuch et al. 2011, ESI¹) of the NASA Exoplanet Archive's HZ rocky planets.
* **Superhabitability boost.** A boost of 1–3× (ASSUMED) applies to the fraction of K-dwarf planets (v2; G/K in v1) meeting the Schulze-Makuch, Heller & Guinan 2020 criteria.
* **Cross-lineage tool use.** Tool use evolved independently many times on Earth (primates, corvids, octopus, sea otters, dolphins, elephants). The animals → tools step is therefore modelled as fast and repeatable: Earth's 0.597-Gyr interval is divided by 3–7 independent origins.

**Literature baseline (`baseline`).** Hard-step expected times are log-uniform over 1e-3–1e3 Gyr, then updated on Earth's dated fossil record with the observer-selection correction of Snyder-Beattie et al. 2021, which favours slow, rare steps. **The choice between these two framings explains most of the ~6-orders-of-magnitude gap between the two headline numbers.**
""")
c, o = E["conservative"], E["optimistic"]
L.append(f"""**Archive inputs** (pscomppars, {ARCHIVE_PULL}: {HZ['total_confirmed_rows']:,} confirmed planets):
* HZ rocky planets (R < 1.8 R⊕): {HZ['conservative_HZ_R_lt_1.8']} conservative and {HZ['optimistic_HZ_R_lt_1.8']} optimistic, or {HZ['conservative_rocky_incl_cool_hosts_clamped']} and {HZ['optimistic_rocky_incl_cool_hosts_clamped']} including TRAPPIST-1 with Teff clamped to 2600 K.
* Mean ESI: {c['mean']:.3f} (conservative) and {o['mean']:.3f} (optimistic).
* Top ESI: {', '.join(f"{n} {e:.3f}" for n, e in list(zip(o['names'], o['esi4']))[:6])}.
* No confirmed Archive planet meets the superhabitable criteria (K host, 1.0–1.5 R⊕, 282–302 K assumed surface temperature). The closest is Kepler-62 f (K host, 1.41 R⊕, 7 Gyr; too cold under the assumed temperature).
""")
L.append("## Variables and sources\n")
L.append("Every variable lives in [`params.yaml`](params.yaml). `best` is the value used in the deterministic point estimate; the default is the geometric mean for log-uniform and the midpoint for uniform.\n")
L.append("| variable | distribution / range | best | meaning | source |")
L.append("|---|---|---|---|---|")
for sec in ("params", "multipliers"):
    for k, s in cfg[sec].items():
        scope = " (user scenarios only)" if "scenarios" in s else ""
        L.append(f"| `{k}` | {rng_(s)} | {s.get('best', 'default')} | {cell(s.get('unit', ''))}{scope} | {cell(s.get('source', ''))} — {cell(s.get('url', ''))} |")
for st in cfg["hard_steps"]:
    L.append(f"| `tau_{st['name']}` | per scenario (baseline log-uniform 1e-3–1e3 Gyr; headline = Earth's interval) | Earth interval | expected waiting time; completed on Earth {st['earth_gya']} Ga | {cell(st['source'])} — {st['url']} |")
for r_ in v2.variable_rows(cfg): L.append(r_)
for k, s in cfg["scenarios"]["nathan_headline"]["extra_params"].items():
    L.append(f"| `{k}` | {rng_(s)} | {s.get('best')} | {cell(s['unit'])} (headline only) | {cell(s['source'])} — {cell(s['url'])} |")
L.append(f"| `w_similarity` | bootstrap mean of ESI^k over Archive HZ rocky planets | {c['mean_pow']['1']:.3f} | similarity weight (similarity/headline scenarios) | Schulze-Makuch+2011 Astrobiology 11, 1041 — https://phl.upr.edu/projects/earth-similarity-index-esi |")
for k in ("species_concurrent_per_tool_world", "species_cumulative_per_tool_world"):
    s = cfg["species"][k]
    L.append(f"| `{k}` | {rng_(s)} | {s['best']} | {cell(s['unit'])} | {cell(s['source'])} — {cell(s['url'])} |")
L.append("\nRanges marked **ASSUMED** have no quantitative literature value. **USER** marks Nathan's own inputs, which are kept separate from literature values.\n")
L.append(prov.section(cfg))
L.append("## Results: all scenarios\n")
L.append("| scenario | samples | median worlds now | 10th–90th pct | mean | P(N<1) | median species now | median worlds ever | median NN distance (ly) |")
L.append("|---|---|---|---|---|---|---|---|---|")
for k, s in S.items():
    if "N_now" not in s: continue
    a = s["N_now"]; sp = s.get("species_now"); ev = s.get("N_ever"); d = s.get("spacing", {}).get("median", {})
    nn = (fmt(d.get("nn_median_ly")) + (" (N<1)" if d.get("N", 1) < 1 else "")) if d.get("nn_median_ly") else "–"
    lab = f"**{k}** (headline)" if k == head else (f"{k} (literature)" if k == lit else k)
    if s.get("model_version") == "v2": lab += " [v2]"
    L.append(f"| {lab} | {s.get('n', 1000000)} | {fmt(a['median'])} | {fmt(a['p10'])} – {fmt(a['p90'])} | {fmt(a['mean'])} | {a['P_lambda_lt1']:.3f} | {fmt(sp['median']) if sp else '–'} | {fmt(ev['median']) if ev else '–'} | {nn} |")
pf = S.get("nathan_factor_effects", {})
if pf:
    L.append(f"\nEffect of the headline's new factors (paired draws): without superhabitability the median is {fmt(pf['nathan_headline_no_superhab']['median_N'])} (headline ×{pf['nathan_headline_no_superhab']['ratio_of_medians']:.2f}); "
             f"without cross-lineage tool use it is {fmt(pf['nathan_headline_no_tooluse']['median_N'])} (×{pf['nathan_headline_no_tooluse']['ratio_of_medians']:.2f}).")
L.append("\n[v2] = re-run with the multi-spectral (M/K/G/F) + multiphase model; unmarked scenarios are the v1 model (G/K + M hosts, one phase).")
L.append("\nScenario definitions are in `params.yaml` under `scenarios:`. Full statistics, sensitivity tables and ESI-exponent variants are in [`results/results_summary.md`](results/results_summary.md).\n")
ne_sw = next((f"~{o['swing']:.1f} orders of magnitude" for o in H["sens"] if o["param"] in ("ne_K", "ne_gk")), "less than one order of magnitude (it is not among the top 15 drivers)")
rc_h = H.get("radio_capable", {}).get("N_now", {}); rc_b = B.get("radio_capable", {}).get("N_now", {})
L.append("## What it means (plain language)\n")
L.append(f"""* **Headline: radio-or-better civilizations now.** About **{fmt(rc_h.get('median'))}** in Nathan's headline (P(<1) ≈ {rc_h.get('P_lambda_lt1', float('nan')):.0%}) and **{fmt(rc_b.get('median'))}** in the literature baseline (P(<1) ≈ {rc_b.get('P_lambda_lt1', float('nan')):.0%}). Radio-or-better is the stage we could in principle detect. The stone-age-or-greater counts below are the secondary metric.
* **If Earth's history is typical** (Nathan's headline), the Milky Way has about **{fmt(h['median'])}** worlds with stone-age-or-better tool users right now, and the typical distance to the nearest one is about **{fmt(hs['nn_median_ly'])} light-years**. The range is very wide ({fmt(h['p10'])} to {fmt(h['p90'])}), but under these assumptions it is unlikely we are alone (P(N<1) ≈ {h['P_lambda_lt1']:.0%}).
* **If Earth's history is treated as a lucky draw** that we see only because we exist (the literature baseline), the median falls to **{fmt(b['median'])}**, and we are probably the only such world right now (P(N<1) ≈ {b['P_lambda_lt1']:.0%}).
* **The data cannot yet decide between those two views.** The biggest swings come from how often planets have both land and ocean, how long a stone-age-or-later phase lasts, plate tectonics, and the hard-step timescales. Star counts and η⊕ matter much less (η⊕ for K stars swings the headline by {ne_sw}).
* **What Nathan's two new factors do.** Superhabitable worlds change the answer only slightly (×{pf.get('nathan_headline_no_superhab', {}).get('ratio_of_medians', float('nan')):.2f}). Treating tool use as fast and repeatable matters more (×{pf.get('nathan_headline_no_tooluse', {}).get('ratio_of_medians', float('nan')):.1f}). This is probably mostly through faster re-emergence after a collapse, because the first arrival moves by only ~0.5 of ~4.4 Gyr.
* **Stone-age worlds are effectively invisible** at interstellar distances, so a large N is consistent with the silence we observe.
* **Most tool-using worlds would still be in the stone age.** That is why the radio-or-better headline is far below the stone-age count: in the stage breakdown, most tool-using time is spent in the lithic stage, because Earth took 3.3 Myr to get from stone tools to farming.
* **K dwarfs dominate.** Orange K stars supply most of N in both framings ({100*H['by_type']['K']['share_of_mean']:.0f}% headline, {100*B['by_type']['K']['share_of_mean']:.0f}% baseline). They are ~1.4–4.5× more common than G stars, have a higher η⊕ range and long habitable windows. M dwarfs are ~6–10× more numerous than K dwarfs but carry the flare and tidal-locking/water-loss penalties. The superhabitability boost (K only) adds just a few percentage points. F stars contribute ~0.1%: they are rare (~2–3% of stars), their continuously-habitable-zone windows (1.4–5 Gyr, Cuntz & Guinan 2016) are mostly shorter than the ~4-Gyr Earth-like path to tool use, and they carry a UV penalty.
""")
if "nathan_headline_ocean" in S and "baseline_ocean" in S:
    import math
    def _r(sc):
        a = S[sc]["N_now"]; r = S[sc]["radio_capable"]["N_now"]
        return (f"| `{sc}` | {a['median']:.3g} | {a['p10']:.3g}–{a['p90']:.3g} | {math.log10(a['p90']/a['p10']):.2f} | {a['P_lambda_lt1']:.3f} | "
                f"{r['median']:.3g} ({r['p10']:.3g}–{r['p90']:.3g}) | {S[sc]['by_type']['M']['share_median']:.4f} |")
    L.append("## Ocean-intelligence path (2026-10-17)\n")
    L.append("""Tool-using intelligence is not required to arise on land. The `*_ocean` scenarios add an **ocean path**: ocean-dominated worlds (FGK: `f_ocean_world_gk` 0.5–1, Simpson 2017; M: `f_ocean_world_m` 0.21–0.56, Tian & Ida 2015, Luque & Pallé 2022), each capped at 1 − (land-path fraction) so no body is counted twice, times an ASSUMED `f_ocean_fecundity` (0.01–1). `f_m_water` and `f_land_and_ocean` apply only to the land path. The tool-use step is unchanged (octopus and dolphin tool use are already counted in `n_tool_origins`). Ocean lineages reach industry, and so radio and spaceflight, only with `p_ocean_to_industrial` (ASSUMED log-uniform 1e-4–0.3; fire/metallurgy barrier: Lingam, Balbi & Mahajan 2023; Balbi & Frank 2024); the rest stay pre-industrial. The ocean parameters come from a separate random stream, so every other draw is identical to the parent scenario (paired comparison).

| scenario | median N_now | 10–90% | width (dex) | P(N<1) | radio-capable median (10–90%) | M-dwarf share (median) |
|---|---|---|---|---|---|---|
""" + "\n".join(_r(x) for x in ("nathan_headline", "nathan_headline_ocean", "baseline", "baseline_ocean")) + """

![ocean comparison](results/ocean_comparison.png)
""")
if os.path.exists("rigor/bounds.json"):
    _B = json.load(open("rigor/bounds.json")); _S = json.load(open("rigor/sobol.json"))
    L.append("## Rigor checks (interval bounds, held-out, leakage, sensitivity)\n")
    L.append("Guaranteed bounds on N_now over the full prior support (python-flint/Arb interval arithmetic; normal priors without an upper limit are cut at +6 sd). They show what the priors make *possible*. The MC range shows what they make *likely*. Details: [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md).\n")
    L.append("| scenario | guaranteed min | guaranteed max | MC median | MC 10–90% |\n|---|---|---|---|---|")
    for _s, _b in _B["scenarios"].items():
        L.append(f"| `{_s}` | {_b['N_now_lower']:.3g} | {_b['N_now_upper']:.3g} | {_b['MC']['median']:.3g} | {_b['MC']['p10']:.3g}–{_b['MC']['p90']:.3g} |")
    L.append("\nNo factor is fitted to data, so there is no fitted trend to hold out; the two Archive-estimated quantities pass or fail as reported in the summary. Top first-order Sobol drivers of log10 N (headline): " + ", ".join(f"`{k}` {v:.2f}" for k, v in list(_S["nathan_headline"]["S1"].items())[:5]) + ".\n\n![sobol](rigor/sobol_ranking.png)\n")
    if os.path.exists("rigor/bounds_v2.json"):
        _B2 = json.load(open("rigor/bounds_v2.json")); _PB = json.load(open("rigor/pbox.json")); _V = json.load(open("rigor/v3.json"))
        L.append("**Tightened bounds (Oct 19).** The bounds were tightened with an exact hypoexponential CDF, a sharper occupancy floor and branch-and-bound; all remain rigorous for the model equations. Guaranteed min / max: " + "; ".join(f"`{k}` {v['bnb'][0]:.3g} / {v['bnb'][1]:.3g} (was {v['old'][0]:.3g} / {v['old'][1]:.3g})" for k, v in _B2.items()) + ".")
        L.append("\n**P-box 90% coverage interval** (95% confidence; holds if every [GUESS] range is honest): " + "; ".join(f"`{k}` [{v['coverage90'][0]:.3g}, {v['coverage90'][1]:.3g}]" for k, v in _PB.items()) + ". This is nearly the full hard range: the guesses dominate. Also new: linked inputs (`links:`), binding factors, Sobol QMC, and an independent re-implementation, `rigor/check.py`, which agrees to within 1e-11 relative error.")
        L.append("\n**Oct 21 features** (paired 1e5-draw variants `*_mult`, `*_moons`, `*_ab`). The multiplicity cut (triple+ systems; Raghavan+2010, Offner+2023, Winters+2019) changes the median by " + f"{_V['nathan_headline_ocean_mult']['paired_median_log10_ratio']:+.3f} dex. Multi-moon civilisations change it by {_V['nathan_headline_ocean_moons']['paired_median_log10_ratio']:+.3f} dex and put {_V['nathan_headline_ocean_moons']['multi_civ_share_of_N']:.1%} of N (headline_ocean) in multi-civilisation systems. Full details: [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md).\n")
    if os.path.exists("rigor/v5.json"):
        _5 = json.load(open("rigor/v5.json")); a5, b5 = _5["nathan_headline_ocean_linked"]["_v5"], _5["baseline_ocean_linked"]["_v5"]
        L.append(f"**Oct 26 data-anchored new variables (v5).** These are metallicity occurrence (Wang & Fischer 2015 + Hayden+2015), galactic-habitable-zone exposure spread with radial migration (Frankel+2018), oxygenation timing for fire-level O2 (land path only) and extinction recovery (Kirchner & Weil 2000). Guess-based candidates were removed. **Radio-or-better median:** headline_ocean_linked {a5['parent_radio_p10_p50_p90'][1]:.3g} → **{a5['radio_p10_p50_p90'][1]:.3g}** (10–90% {a5['radio_p10_p50_p90'][0]:.3g}–{a5['radio_p10_p50_p90'][2]:.3g}, P(<1) {a5['P_radio_lt_1']:.2f}); baseline_ocean_linked {b5['parent_radio_p10_p50_p90'][1]:.3g} → **{b5['radio_p10_p50_p90'][1]:.3g}** (P(<1) {b5['P_radio_lt_1']:.2f}). Chart: ![v5](rigor/v5_radio.png)\n")
    if os.path.exists("rigor/v8.json"):
        _8 = json.load(open("rigor/v8.json")); v8, b8 = _8["v8"], _8["baseline_v8"]
        L.append(f"**Nov 9 v8.** Nine data-backed features on top of v5 (land/ocean from Boley 2025 + Höning & Spohn 2023; η⊕ Bryson 2021 / Gillis 2026; thick-disk Zink 2023; recovery Lyson/Kirchner; glacial PAGES; impacts Harris & Chodas; M-flare JWST bound; pt_best Skemer 2025). `q_regress` Seshat floor dropped after audit. **Radio-or-better median:** v5 {v8['v5_radio_p10_p50_p90'][1]:.3g} → **{v8['radio_p10_p50_p90'][1]:.3g}** (10–90% {v8['radio_p10_p50_p90'][0]:.3g}–{v8['radio_p10_p50_p90'][2]:.3g}, P(<1) {v8['P_radio_lt_1']:.2f}; stone-age-or-greater {v8['stone_median']:.3g}); baseline {b8['v5_radio_p10_p50_p90'][1]:.3g} → **{b8['radio_p10_p50_p90'][1]:.3g}** (P(<1) {b8['P_radio_lt_1']:.2f}). Paired shift +{v8['paired_dex_radio_median']:.3f} dex. Sensitivities: env-paced {_8['v8_envpaced']['radio_p10_p50_p90'][1]:.3g}; Tyrrell replaces PT×moon {_8['v8_tyrrell']['radio_p10_p50_p90'][1]:.3g}; Tyrrell replaces moon only {_8['v8_tyrrell_moon']['radio_p10_p50_p90'][1]:.3g}. Audit: PASS. Details: [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md) §11, [`rigor/v8.json`](rigor/v8.json), [`v8_audit_fixes.md`](rigor/v8_audit_fixes.md). Chart: ![v8](rigor/v8_radio.png)\n")
        L.append("**Nov 30 v9 (new headline).** Same v8 scenario with the M-dwarf flare cap updated from 0 of 6 JWST thermal-emission nulls (high 0.39) to 0 of 9 (high 0.28 = 1−0.05^(1/9), two-decimal rounding). Added LTT 1445 A b (Ih et al., arXiv:2611.17300, unreviewed 12 Nov 2026 preprint), GJ 3929 b (Xue+2025, doi:10.3847/2041-8213/ae2098), and GJ 1132 b (Xue+2024, ApJL 973 L8). **Radio-or-better median:** 73.5 → **72.7** (10–90% 0.0726–4.05e4, P(<1) 0.223; stone-age-or-greater 2.40e4); literature baseline 1.03e-4 → **1.02e-4**. Paired shift vs v5 +0.305 dex. Audit: PASS. Details: [`rigor/v9_jwst.md`](rigor/v9_jwst.md).\n")
    if False and os.path.exists("rigor/v4.json"):
        _4 = json.load(open("rigor/v4.json")); a, bb = _4["nathan_headline_ocean_linked"], _4["baseline_ocean_linked"]
        L.append(f"**Oct 26 new variables** (metallicity/phosphorus, GHZ sterilisation, oxygenation timing, extinction recovery, fuel/ore, climate thermostat, subsurface oceans; paired variants `*_linked_v4`). Radio-or-better median: headline_ocean_linked {a['_v4']['parent_radio_p10_p50_p90'][1]:.3g} → {a['_v4']['radio_p10_p50_p90'][1]:.3g}; baseline_ocean_linked {bb['_v4']['parent_radio_p10_p50_p90'][1]:.3g} → {bb['_v4']['radio_p10_p50_p90'][1]:.3g}. Interstellar expansion (`*_v4x`) is reported separately as an upper-tail wildcard: {a['_v4x']['radio_p10_p50_p90'][1]:.3g} and {bb['_v4x']['radio_p10_p50_p90'][1]:.3g}. Chart: ![v4](rigor/v4_radio.png)\n")
if os.path.exists("rigor/v6_probe.json"):
    _J6 = json.load(open("rigor/v6_probe.json")); _hd = _J6["scenarios"].get("nathan_headline_ocean_linked_v5", {}).get("v6b_location_sweep", {})
    _em = _hd.get("Earth-Moon L4/L5 (searched)", {}).get("sweep", {}).get("1", {})
    L.append("## No-probe (Fermi) side analysis (2026-10-28)\n")
    L.append("A side analysis, **not applied to the headline** (still conditioned on the v5 draws; the published headline is now v9, median 72.7). It asks how the radio-or-better distribution changes if we condition on no alien probe having been found near Earth. Each v5 draw is weighted by P(no probe | draw) = exp(-f_send x f_det x probe arrivals still alive). Probe arrivals are counted from every civilization that ever reached the spacefaring stage, using the model's own history. Crossing times come from Hart (1975) and Nicholson & Forgan (2013). The searched regions come from Freitas & Valdes (1980, 1985) and Valdes & Freitas (1983). Probe lifetimes per parking location combine the Grun et al. (1985) meteoroid flux, cross-checked against the lunar cratering record, with published orbit-stability studies. f_send and f_det are [GUESS] and are only swept, never fixed. "
             + (f"The only regions actually searched, the Earth-Moon Lagrange points, empty within about a century, so even with f_send x f_det = 1 the headline median only drops to {_em['radio_median']:.3g}. " if _em else "")
             + "Long-lived parking spots (Trojans, main belt) would constrain strongly, but they have not been searched to metre-scale limits. Details: [rigor/RIGOR_SUMMARY.md](rigor/RIGOR_SUMMARY.md) section 10, [`rigor/v6_probe.json`](rigor/v6_probe.json), charts [`v6_probe.png`](rigor/v6_probe.png) and [`v6b_probe.png`](rigor/v6b_probe.png).\n")
L.append("## Caveats\n")
L.append("""* **Prior-dominated.** Defensible priors move the median by more than 20 orders of magnitude (`snyder_beattie_priors` 5.5e-21 vs the headline). Read medians as summaries of the stated uncertainty, not measurements.
* **The headline assumes Earth's timeline is typical** and skips the observer-selection correction. ESI measures only bulk size, density, escape velocity and temperature; the temperature is assumed from insolation (Earth-like albedo and greenhouse). It says nothing about biology.
* **Superhabitability inputs.**
  * The 1–3× boost and the qualifying fraction are ASSUMED; neither source paper gives a number.
  * Schulze-Makuch et al. 2020 list 24 candidates, of which only 23 names were legible in the available figure. Most are unconfirmed KOIs.
* **Tool-use inputs.** Mapping "number of independent tool-use origins" onto a rate is ASSUMED. Non-hominin origins cannot be dated (behaviour rarely fossilises), and only hominins reached intentional stone flaking (capuchin and macaque flakes are unintentional by-products).
* **Several brackets are ASSUMED:** M-dwarf penalties, sterilisation rate, recurrence, self-inflicted risk, metallicity ramp, moon-host fraction. The Rare-Earth multipliers are treated as independent.
* **Species counts** assume Earth's hominin radiation is typical: on average 2.38 coexisting species, 15 over ~3.3 Myr (Smithsonian Human Origins). They depend on how finely taxonomists split species.
* **Spacing assumptions.** Nearest-neighbour distances assume random placement in a 50,000-ly-radius, 1,000-ly-thick disk (≈7.9e12 ly³, a user-supplied figure). Below 1 expected world they are formal only.
* **Ocean path.** `f_ocean_fecundity` and `p_ocean_to_industrial` are ASSUMED; a stalled ocean lineage is assumed to keep the same episode length as a full stage chain. It adds many pre-industrial worlds but few radio-capable ones.
""" + v2.caveats() + """* **Sample sizes.** 2e5–1e6 per scenario. Importance-weighted scenarios have smaller effective sample sizes (see `results_summary.md`).
""")
if os.path.exists("seti/summary.json"):
    SE = json.load(open("seti/summary.json"))
    L.append("## SETI scan log\n")
    L.append(SE["readme_text"] + "\n")
L.append("## Reproduce\n")
L.append("""```bash
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python tools/fetch_data.py          # NASA Exoplanet Archive pscomppars (~80 MB) + KOI rows
python hz_archive.py && python esi.py && python superhab.py      # derived data in data/
python drake_model.py               # all scenarios in params.yaml (n_samples each; slow at 1e6)
python drake_model.py --scenario nathan_headline --n 200000      # one scenario (run several in parallel)
python drake_model.py --analyze-only                              # stats, charts, results_summary.md
python tools/build_readme.py        # refresh this README from results (uses tools/v2_sections.py)
```
Raw samples (`results/*.npz`, several hundred MB) and `data/pscomppars.csv` are not committed. They regenerate from the commands above, and the random seed is fixed in `params.yaml`.

## Add or change a variable
* **New habitability factor:** add an entry under `multipliers:` in `params.yaml` with `dist`, `low`/`high` (or `value`), `applies_to: [gk, m]`, `source` and `url`. It is sampled automatically, applied, and included in the sensitivity tornado.
* **New evolutionary step:** add an entry under `hard_steps:` with `earth_gya` (when it happened on Earth).
* **Scenario-specific change:** add `overrides:` (replace an existing variable) or `extra_params:` (new scenario-only variable) under the scenario. Then list the scenario in `run.scenarios_to_run`.
* **New host type or stage:** host classes live under `star_classes.classes` (per-class `f_star`, `ne`, `th_gyr`, `n_giant_hz`, `penalty_params`); stages under `multiphase` (`advance_params`, `hazard_params`). A scenario uses them with `multispectral: true` / `multiphase: true`. Multipliers can target single classes with `applies_to: [K]` etc.
* **Headline:** set `run.headline_scenario`. `run.literature_baseline` is always reported alongside it.
* Supported distributions: `fixed`, `uniform`, `loguniform`, `normal` (with optional min/max), `lognormal10`, `one_plus_loguniform`.

## License and credit
Model by Nathan A. Meeks. MIT License (see `LICENSE`). Literature values belong to their cited authors. Exoplanet data: NASA Exoplanet Archive (https://exoplanetarchive.ipac.caltech.edu), operated by Caltech/IPAC under contract with NASA.
""")
open("README.md", "w").write("\n".join(L))
print("README.md written", len(L))
