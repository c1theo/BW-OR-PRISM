# BW-OR-PRISM: 19-Registry Exact Zero-Drift Combinatorial & Physical Engineering Verification Suite

**Author:** Theo Coleman, BespokeWorks AI Ltd (`https://bespokeworks.ai`, `theo@bespokeworks.ai`)  
**License:** MIT (verification suite) / CC-BY-4.0 (preprints & benchmark manifests)

## Companion Open Preprints (CC-BY-4.0 Direct PDFs)
- **Paper #19 (9-Registry Combinatorial Suite):** [`P19_combinatorial_prism_suite_Preprint.pdf`](https://github.com/c1theo/bespokeworks-benchmark-records/releases/download/v2026.12.26-wave2-or-science-ai/P19_combinatorial_prism_suite_Preprint.pdf)
- **Paper #26 (8-Registry Industrial Scheduling & Logistics Suite):** [`P26_industrial_scheduling_logistics_prism_Preprint.pdf`](https://github.com/c1theo/bespokeworks-benchmark-records/releases/download/v2026.12.26-wave2-or-science-ai/P26_industrial_scheduling_logistics_prism_Preprint.pdf)
- **Paper #22 (Non-Convex Physics: MINLPLib + PGLib AC-OPF):** [`P22_nonconvex_physics_minlp_acopf_Preprint.pdf`](https://github.com/c1theo/bespokeworks-benchmark-records/releases/download/v2026.12.26-wave2-or-science-ai/P22_nonconvex_physics_minlp_acopf_Preprint.pdf)

---

## Verified 19-Registry Coverage (`results/bw_or_prism_19_registry_manifest.json`)

Every engine in the `BW-OR-PRISM` family is built clean-room in native C++20 + OpenMP (zero external heuristic solver wrappers) paired with exact integer/LP/MIP/CP-SAT dual closure and mandatory independent zero-drift certificate replay:

### Part 1: 9-Registry Combinatorial Suite (Paper #19, 385 Official Instances, 5,000+ Verified Runs)
1. **CVRPLIB XLTW-Test v2 (`100` instances, `416,241` customers):** `100W-0T-0L` sweep over v1 (`p = 3.896e-18`), `-234` vehicles (`19,124 -> 18,890`), `-247,983` exact integer distance (`100/100` `0`-drift).
2. **CVRPLIB XL (`20` instances):** `v2-SISRs` `4.8354%` vs `v1` `6.1912%` (`19W-0T-1L`, `p = 5.722e-06`).
3. **TSPLIB95 (`31` instances up to `usa13509`):** Part A `#1` `0.3162%` mean gap (`14/31` exact OPT); Part B 6 Giants `0.1800%` mean gap (`0`-drift).
4. **DIMACS Max-Clique (`46` graphs):** `46/46` (`100.0%`, `0.0000%` gap) exact BKS matched, `34/46` proved `OPT*`, `-51.91%` B&B nodes (`p = 9.537e-07`).
5. **PSPLIB RCPSP (`60` instances `j30/j60/j120`):** `43/60` exact BKS matched (`20/20` `j30` proved `OPT*`, `0.566%` MeanDevBKS).
6. **QAPLIB (`32` instances up to `tai150b`):** `21/32` combined exact BKS (`0.3622%` Part A 1T mean gap).
7. **Stanford Gset Max-Cut (`33` graphs `G1..G81`):** Sweeps all 4 controlled ablations (`p <= 3.26e-05`), `9/33` exact BKS.
8. **DIMACS Graph Coloring (`37` CMU COLOR02 graphs):** `#1` Part A SumMeanK (`2,222.6`), `12/37` exact BKS incl. `le450_15c = 15` OPT.
9. **INRC-II Online Nurse Rostering (`26` multi-week instances, `50,540` nurse-days):** `26/26` official Java `validator.jar` `0`-drift feasible (`-22.10%` vs Myopic Exact CP-SAT, `p = 2.16e-05`).

### Part 2: 8-Registry Industrial Scheduling & Logistics Suite (Paper #26, 587 Official Instances, 6,547 Verified Runs, `$0.00` Cloud)
10. **BPPLIB 1D-BPP (`135` instances):** `111/135` (`82.2%`) BKS matched, `97/135` (`71.9%`) proved `OPT*`.
11. **OR-Library / UflLib FLP (`70` instances):** `67/70` (`95.7%`) BKS matched (`46/46` UFLP), `38/70` proved `OPT*`.
12. **OR-Library MKP (`66` instances):** `34/66` matched (`12/12` Classic `OPT*`), `0.781%` LP gap (`0.386%` CertGap).
13. **OR-Library SCP + Italian Railway Crew (`68` instances up to `507x63,009`):** `58/68` (`85.3%`) matched, `40/68` proved `OPT*` (incl. `rail516=182`, `rail582=211`).
14. **ZIB SteinLib (`68` instances up to `1k` nodes):** `68/68` (`100.0%`, `+0.0000%` RefGap) matched, `67/68` (`98.5%`) proved `OPT*`.
15. **SINTEF Li & Lim PDPTW (`60` instances `100-600` customers):** `32/60` BKS `K` (`22/24` on `100`-customer tier), `p = 6.95e-08` Wilcoxon vs NoGES.
16. **Taillard PFSP (`60` instances across all 12 tiers up to `500x20`):** `+0.3201%` Mean ARPD (Median `0.00%`), `32/60` matched, `5/12` tiers `100%` `OPT*`.
17. **Classic FJSP (`60` Brandimarte/Barnes/Hurink instances):** `52/60` (`86.7%`) matched, `43/60` (`71.7%`) proved `OPT*` (`+0.0722%` RefGap).

### Part 3: 2-Registry Non-Convex Physical Engineering Suite (Paper #22)
18. **MINLPLib (`BW-MINLP-PRISM`):** Clean-room exact-verified non-convex mixed-integer nonlinear optimization benchmark.
19. **PGLib-OPF AC-OPF (`BW-ACOPF-PRISM`):** Sparse polar Newton/interior-point AC optimal power flow with exact power-balance verification.

## Honest Scope Disclosures
- Across mature static combinatorial registries (`CVRPLIB XL`, `TSPLIB95`, `DIMACS`, `PSPLIB`, `QAPLIB`, `Gset`, `BPPLIB`, `FLP`, `MKP`, `SCP`, `SteinLib`, `PDPTW`, `PFSP`, `FJSP`), `BW-OR-PRISM` claims **0 strict new open-problem world records** beyond modern published literature, transparently disclosing every open gap and non-significant single-arm ablation pair in Papers `#19`, `#22`, and `#26`.

## Standalone Verification Audit

```bash
pip install pytest
pytest -v test_or_manifest_verification.py
```
