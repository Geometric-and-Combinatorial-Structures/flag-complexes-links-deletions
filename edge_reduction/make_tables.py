"""Writes LaTeX table rows (sizes for k = 1 and k = 2, and times for k = 2) from results/results_k1.json and results/results_k2.json
(produced by reduction_experiments.py) into results/table1.tex, table2.tex and table3.tex."""
import json

NAMES = {"square": "square", "circle": "noisy circle", "sphere": "sphere", "torus": "torus", "cube": "cube", "digits": "digits"}

def num(x): return "--" if x is None else f"{x:,}".replace(",", "\\,")
def t_collapse(x): return "$<$0.01" if x < 0.01 else f"{x:.2f}"
def t_ours(x): return "$<$0.1" if round(x, 1) == 0 else f"{x:.1f}"
def t_pers(x):
    if x is None: return "--"
    if x < 0.001: return "$<$0.001"
    return f"{x:.3f}" if x < 1 else f"{x:.2f}"

def size_rows(R):
    return [f"{NAMES[r['name']]} & {r['d']} & {r['r']:g} & {num(r['edges'])} & {num(r['gudhi'])} & {num(r['ours'])} & "
            f"{num(r['simp0'])} & {num(r['simpg'])} & {num(r['simpo'])} \\\\" for r in R]

def time_rows(R):
    return [f"{NAMES[r['name']]} & {r['d']} & {t_collapse(r['t_gudhi'])} & {t_ours(r['t_ours'])} & {t_pers(r['tp0'])} & "
            f"{t_pers(r['tpg'])} & {t_pers(r['tpgo'])} \\\\" for r in R]

if __name__ == "__main__":
    R1 = json.load(open("results/results_k1.json")); R2 = json.load(open("results/results_k2.json"))
    tables = {"table1.tex": size_rows(R1), "table2.tex": size_rows(R2), "table3.tex": time_rows(R2)}
    for fn, rows in tables.items():
        open(f"results/{fn}", "w").write("\n".join(rows) + "\n")
        print(f"% results/{fn}"); print("\n".join(rows))
    print("% all diagrams coincide:", all(r["same"] for r in R1 + R2))
