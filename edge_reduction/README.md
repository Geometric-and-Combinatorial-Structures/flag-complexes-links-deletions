# Edge reduction of flag filtrations by acyclic links

This folder is **not** part of the verification of the paper. It contains an independent implementation of a
homological criterion for removing edges from a flag filtration without changing its persistent homology:

> an edge e = {a, b} with filtration value f(e) can be removed without changing the persistence diagrams in
> degrees <= k (over a field) if, for every t >= f(e), the link L_t(e) (the clique complex of the common
> neighbourhood of a and b at time t) has vanishing reduced homology in degrees -1, ..., k-1.
> For k = 1 this says that L_t(e) is nonempty and connected for every t >= f(e).

This criterion, with an approximate version, batch deletions and vertices of lower-star filtrations, is due to

> S. Pritam, *Homological trimming and regularity of filtrations via local obstruction modules*,
> arXiv:2609.28160 (2026), Theorem 4.2 and Corollary 4.3.

Pritam's certificates are homological: they do not imply homotopy equivalence. With integral coefficients and links
that are acyclic in all degrees, removing an edge is a homotopy equivalence (the suspension of a connected,
integrally acyclic complex is contractible); this fails over a field (Remark 3.1 of the paper).

| File | Contents |
|---|---|
| `acyclic_reduction.py` | `FlagFiltration` and the tests for removing an edge: `removable_k1` (union-find), `removable_k` (persistence of the link), `removable_cone` (dominated edges, as in edge collapse); `reduce` removes edges by decreasing filtration value until nothing changes. |
| `check_persistence_reduction.py` | On 300 random filtrations and three variants (k = 1, k = 2, cone links) the persistence diagrams over F_2 before and after the reduction coincide; on 200 more, the union-find test for k = 1 agrees with the general test. A few seconds. |
| `reduction_experiments.py` | Compares the reduction with GUDHI's edge collapse on Vietoris-Rips filtrations of 400 points (square, noisy circle, sphere, torus, cubes in dimension 3-8, handwritten digits). `python3 reduction_experiments.py 1` (a few minutes) or `2` (about half an hour, about 7 GB of memory) writes `results/results_k1.json` or `results/results_k2.json`. Fixed seed. |
| `make_tables.py` | Writes LaTeX rows from the two JSON files into `results/table1.tex`, `table2.tex`, `table3.tex`. |
| `results/` | Results of one run. Edge counts, simplex counts and diagrams are deterministic; times depend on the machine. |

In these runs the reduction is implemented in Python and is much slower than GUDHI's edge collapse (written in C++);
the time it saves in the persistence computation does not pay for it.

Usage, from this folder:

```
pip install -r requirements.txt
python3 check_persistence_reduction.py
python3 reduction_experiments.py 1 && python3 make_tables.py   # needs both results_k1.json and results_k2.json
```
