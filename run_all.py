"""Runs every verification.  Usage:  python3 run_all.py [--skip-small]

The experiments of Section 9 (reduction_experiments.py, make_tables.py) are not run here; see README.md."""
import subprocess, sys
scripts = ["check_heart_GG.py", "check_presentation_graphs.py", "check_GT.py", "check_K0_G0.py", "check_Gprime.py",
           "check_persistence_reduction.py"]
if "--skip-small" not in sys.argv: scripts.append("check_small_graphs.py")
results = {s: subprocess.call([sys.executable, s]) == 0 for s in scripts}
print("\nSUMMARY")
for s, ok in results.items(): print(("  [OK]   " if ok else "  [FAIL] ") + s)
sys.exit(0 if all(results.values()) else 1)
