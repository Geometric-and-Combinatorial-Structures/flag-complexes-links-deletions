"""Runs every verification of the paper.  Usage:  python3 run_all.py [--skip-small]

The code in edge_reduction/ is not part of the paper and is not run here; see edge_reduction/README.md."""
import subprocess, sys
scripts = ["check_heart_GG.py", "check_presentation_graphs.py", "check_GT.py", "check_K0_G0.py", "check_Gprime.py"]
if "--skip-small" not in sys.argv: scripts.append("check_small_graphs.py")
results = {s: subprocess.call([sys.executable, s]) == 0 for s in scripts}
print("\nSUMMARY")
for s, ok in results.items(): print(("  [OK]   " if ok else "  [FAIL] ") + s)
sys.exit(0 if all(results.values()) else 1)
