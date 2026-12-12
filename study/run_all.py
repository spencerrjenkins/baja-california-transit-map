"""Run the full Tijuana transit gap study pipeline, in order.

Usage:  python study/run_all.py            (all steps)
        python study/run_all.py s09 s11    (only the named steps)

Prerequisite: raw data in study/data/raw (bash study/analysis/s00_fetch_data.sh)
and the evidence inventory (python scripts/assemble.py -> data/canonical.json).
Total run time on a 2020-era 8-core laptop: about 3-4 hours, dominated by
step 9 (two full network rebuilds and all-pairs searches per candidate).
"""
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent / "analysis"
STEPS = [
    ("s01", "s01_zones.py", "Census tracts, blocks, jobs, marginalization"),
    ("s02", "s02_commute.py", "Commute mode and time from census microdata (Rao-Wu bootstrap)"),
    ("s03", "s03_staff_transport.py", "H1: hidden staff transport, national test"),
    ("s04", "s04_street_graph.py", "Street graph with terrain-aware walking and calibrated driving"),
    ("s05", "s05_supply.py", "Documented supply and completeness vs official counts"),
    ("s06", "s06_access.py", "Accessibility under supply bounds L and U"),
    ("s07", "s07_demand.py", "Gravity demand model, assignment, validation (H6)"),
    ("s08", "s08_candidates.py", "Algorithmic candidate generation (G1-G5)"),
    ("s09", "s09_evaluate.py", "Network evaluation of every candidate"),
    ("s10", "s10_hypotheses.py", "Pre-registered hypotheses H3, H4, H5, H8"),
    ("s11", "s11_appraisal.py", "Monte Carlo appraisal, H7, portfolios"),
    ("s11b", "s11b_joint.py", "Joint evaluation of portfolios"),
    ("s16", "s16_sensitivity.py", "One-at-a-time sensitivity"),
    ("s12", "s12_export_layers.py", "Map layers for the desktop atlas"),
    ("s13", "s13_export_app.py", "Atlas content for the desktop app"),
    ("s14", "s14_figures.py", "Paper figures"),
    ("s15", "s15_paper_numbers.py", "Paper numbers and tables"),
]


def main(only):
    py = sys.executable
    for key, script, desc in STEPS:
        if only and key not in only:
            continue
        print(f"== {key}: {desc}", flush=True)
        t0 = time.time()
        subprocess.run([py, script], cwd=HERE, check=True)
        print(f"   done in {time.time() - t0:,.0f} s", flush=True)
    if not only or "paper" in only:
        paper = HERE.parent / "paper"
        for cmd in (["pdflatex", "-interaction=nonstopmode", "main.tex"], ["bibtex", "main"],
                    ["pdflatex", "-interaction=nonstopmode", "main.tex"], ["pdflatex", "-interaction=nonstopmode", "main.tex"]):
            subprocess.run(cmd, cwd=paper, check=False, stdout=subprocess.DEVNULL)
        import shutil
        shutil.copy(paper / "main.pdf", HERE.parents[1] / "app" / "web" / "paper.pdf")
        print("== paper built and copied to app/web/paper.pdf")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
