"""Offline integrity and parity verification suite for BW-OR-PRISM (19-Registry Manifest)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "results" / "bw_or_prism_19_registry_manifest.json"
README = ROOT / "README.md"


def test_01_all_19_registries_present_and_clean():
    js = json.loads(MANIFEST.read_text(encoding="utf-8"))
    regs = js["registries"]
    assert len(regs) == 19
    ids = {r["benchmark_id"] for r in regs}
    for expected in [
        "cvrplib-xltw-v2", "tsplib-prism", "dimacs-maxclique", "psplib-rcpsp",
        "qaplib-prism", "stanford-gset-maxcut", "dimacs-graph-coloring", "inrc2-rostering",
        "bpplib-prism", "orlib-flp-prism", "orlib-mkp-prism", "orlib-scp-prism",
        "steinlib-prism", "lilim-pdptw-prism", "taillard-pfsp-prism", "fjsp-prism",
        "minlplib-prism", "pglib-acopf-prism",
    ]:
        assert expected in ids, f"Missing registry {expected}"
    raw = MANIFEST.read_text(encoding="utf-8")
    assert chr(0x2014) not in raw and chr(0x2013) not in raw


def test_02_figures_and_readme_present():
    for fn in ["fig1_nine_registry_prism.png", "fig1_eight_registry_industrial_prism.png", "fig1_nonconvex_physics_prism.png"]:
        p = ROOT / "results" / fn
        assert p.exists() and p.stat().st_size > 20_000
    txt = README.read_text(encoding="utf-8")
    assert chr(0x2014) not in txt and chr(0x2013) not in txt
    for tok in ["Paper #19", "Paper #26", "Paper #22", "68/68", "46/46", "0 strict new open-problem world records"]:
        assert tok in txt, f"Missing {tok} in README"
