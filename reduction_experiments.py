"""Section 9 (computational experiments): data for Tables 1-3.

Usage:  python3 reduction_experiments.py K      (K = 1 or 2; writes results/results_kK.json)

For each data set, the 1-skeleton of the Vietoris-Rips filtration truncated at radius r is reduced
(a) by GUDHI's edge collapse (SimplexTree.collapse_edges, repeated until the number of edges stabilizes),
(b) by the reduction of Section 8 (acyclic_reduction.py), and (c) by (a) followed by (b).
After each reduction the flag complex is expanded to dimension K+1 and its persistence over F_2 is computed;
the diagrams in degrees <= K are compared with those of the original filtration ("same").
For K = 2 the original filtration of a data set with more than 28000 edges is not expanded (memory);
then "checked_original" is false and the comparison is with the edge-collapsed filtration.

Requires numpy, scipy, scikit-learn and GUDHI. K = 1 takes a few minutes; K = 2 takes about half an hour
and needs about 7 GB of memory. Times depend on the machine.
"""
import sys, os, time, json
import numpy as np, gudhi
from sklearn.datasets import load_digits
from scipy.spatial.distance import pdist
from acyclic_reduction import FlagFiltration, reduce

def rips_graph(P, r):
    st = gudhi.RipsComplex(points=P, max_edge_length=r).create_simplex_tree(max_dimension=1)
    fv = {}; fe = {}
    for s, f in st.get_simplices():
        if len(s) == 1: fv[s[0]] = f
        else: fe[tuple(sorted(s))] = f
    return st, fv, fe

def st_from(F):
    st = gudhi.SimplexTree()
    for v, t in F.fv.items(): st.insert([v], t)
    for a, b, t in F.edges(): st.insert([a, b], t)
    return st

def F_from_st(st):
    fv = {}; fe = {}
    for s, f in st.get_skeleton(1):
        if len(s) == 1: fv[s[0]] = f
        else: fe[tuple(sorted(s))] = f
    return FlagFiltration(fv, fe)

def nedges(st): return sum(1 for s, _ in st.get_skeleton(1) if len(s) == 2)

def gudhi_collapse(st):
    t0 = time.time(); prev = -1
    while True:
        st.collapse_edges(nb_iterations=1); m = nedges(st)
        if m == prev: break
        prev = m
    return st, time.time() - t0

def diagrams(st, k):
    st = gudhi.SimplexTree(st); t0 = time.time(); st.expansion(k + 1); ns = st.num_simplices()
    st.compute_persistence(homology_coeff_field=2, min_persistence=0, persistence_dim_max=True)
    D = {d: sorted((round(b, 9), round(e, 9) if e != np.inf else e) for b, e in st.persistence_intervals_in_dimension(d))
         for d in range(k + 1)}
    return D, ns, time.time() - t0

def datasets():
    rng = np.random.default_rng(2026)
    t = rng.random(400) * 2 * np.pi
    u, w = rng.random(400) * 2 * np.pi, rng.random(400) * 2 * np.pi
    x = rng.standard_normal((400, 3))
    yield "square", 2, rng.random((400, 2)), 0.12
    yield "circle", 2, np.c_[np.cos(t), np.sin(t)] + 0.08 * rng.standard_normal((400, 2)), 0.35
    yield "sphere", 3, x / np.linalg.norm(x, axis=1)[:, None], 0.45
    yield "torus", 3, np.c_[(2 + np.cos(w)) * np.cos(u), (2 + np.cos(w)) * np.sin(u), np.sin(w)], 0.9
    for d, r in ((3, 0.25), (4, 0.55), (6, 0.85), (8, 1.05)):
        yield "cube", d, rng.random((400, d)), r
    X = load_digits().data; P = X[rng.choice(len(X), 400, replace=False)]
    yield "digits", 64, P, float(np.percentile(pdist(P), 8))

if __name__ == "__main__":
    k = int(sys.argv[1]); out = []
    for name, d, P, r in datasets():
        st0, fv, fe = rips_graph(P, r); m0 = len(fe)
        big = (k == 2 and m0 > 28000)
        D0, ns0, tp0 = diagrams(st0, k) if not big else (None, None, None)
        stg, tg = gudhi_collapse(gudhi.SimplexTree(st0)); mg = nedges(stg); Dg, nsg, tpg = diagrams(stg, k)
        F = FlagFiltration(fv, fe); t0 = time.time()
        reduce(F, F.removable_k1 if k == 1 else (lambda a, b: F.removable_k(a, b, k))); to = time.time() - t0
        Do, nso, tpo = diagrams(st_from(F), k)
        F2 = F_from_st(stg); t0 = time.time()
        reduce(F2, F2.removable_k1 if k == 1 else (lambda a, b: F2.removable_k(a, b, k))); tgo = time.time() - t0
        Dgo, nsgo, tpgo = diagrams(st_from(F2), k)
        same = (Dg == Do == Dgo) and (D0 is None or D0 == Dg)
        row = dict(name=name, d=d, n=len(P), r=round(r, 3), edges=m0, gudhi=mg, ours=len(F.edges()), both=len(F2.edges()),
                   simp0=ns0, simpg=nsg, simpo=nso, simpgo=nsgo, t_gudhi=round(tg, 2), t_ours=round(to, 1),
                   t_both=round(tg + tgo, 1), tp0=None if tp0 is None else round(tp0, 3), tpg=round(tpg, 3),
                   tpgo=round(tpgo, 3), same=same, checked_original=not big)
        out.append(row); print(row, flush=True)
    os.makedirs("results", exist_ok=True)
    json.dump(out, open(f"results/results_k{k}.json", "w"), indent=1)
    print("all diagrams coincide:", all(r["same"] for r in out))
