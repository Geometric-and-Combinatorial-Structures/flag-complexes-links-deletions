# Links and deletions in flag complexes: computer verification

Computer checks and experiments for the paper

> M.-E. Frías-Armenta, *Links and deletions in flag complexes: homotopy, homology and persistence*.

Every statement the paper attributes to a computer is checked here. The repository has two parts:
the verification of the counterexamples to Ivashchenko's conjectures on I-contractible graphs (Sections 4, 6
and 10 of the paper), and an implementation of the edge reduction of flag filtrations by acyclic links
(Section 8), with tests and the experiments of Section 9.

## Requirements

* Python 3.8 or later. The checks of the counterexamples use only the standard library.
* `networkx` is needed for `check_small_graphs.py` (Proposition 10.1).
* `gudhi` is needed for `acyclic_reduction.py` and `check_persistence_reduction.py`.
* `numpy`, `scipy` and `scikit-learn` are needed for `reduction_experiments.py`.

`requirements.txt` lists all of them and the versions used for the results in `results/`.

## Usage

```
git clone https://github.com/Geometric-and-Combinatorial-Structures/flag-complexes-links-deletions.git
cd flag-complexes-links-deletions
pip install -r requirements.txt
python3 run_all.py               # every check (about 4 minutes)
python3 run_all.py --skip-small  # every check except the exhaustive search (about 1 minute)
```

Each check script prints one line per check, `[OK]` or `[FAIL]`, and exits with status 0 only if every
check passes.

| Script | Paper | What it checks |
|---|---|---|
| `check_presentation_graphs.py` | Lemma 4.1 | Rebuilds Gamma(P_T) and Gamma(P_I) from the presentations; they equal the stored graphs; the clique complex is exactly the subdivided presentation complex; vertex, edge and triangle counts. |
| `check_GT.py` | Proposition 6.1, Remark 6.2 | N(v) is an induced 4-cycle; f-vector and integral homology of Delta(G_T); the 82 moves of Remark 6.2 are legal and end in a cone; Delta(G_T - v) has the homology of a circle; a flat S_3 connection with non-commuting holonomies. |
| `check_K0_G0.py` | Proposition 6.3 | f-vectors and integral homology of Delta(K0) and Delta(G0); a flat A_5 connection on K0 with nontrivial holonomy; G0 - v is a cone. |
| `check_Gprime.py` | Proposition 6.4, Remark 6.5 | The 487 moves from G0 to G' are legal and produce the stored G'; G' = S^0 * K'; Delta(K') is integrally acyclic; a flat A_5 connection on K' induces a nontrivial homomorphism of pi_1; no vertex of G' is I-contractible; the 4 extra edges of G'' are I-gluable and G'' has no I-contractible vertex and no I-gluable edge. |
| `check_heart_GG.py` | Section 10 | The heart graph of Frías-Armenta (13 vertices) and the graph of Ghosh and Ghosh (11 vertices): the number of gluable pairs (25 of 42 and 8 of 24), none of them at vertex 1; 42 and 24 successive I4 gluings are legal and end in K(13) and K(11). |
| `check_small_graphs.py` | Proposition 10.1 | Exhaustive search over all graphs on at most 9 vertices. |
| `check_persistence_reduction.py` | Theorem 8.1, Corollary 8.2, Lemma 8.6 | On 300 random filtrations and three variants of the hypothesis (k = 1, k = 2, cone links), the persistence diagrams over F_2 before and after the reduction coincide; on 200 more filtrations, the union-find test for k = 1 agrees edge by edge with the general test based on Lemma 8.6. |

## Reduction of flag filtrations (Sections 8 and 9)

| File | Contents |
|---|---|
| `acyclic_reduction.py` | `FlagFiltration` (a graph with values on vertices and edges) and the tests for removing an edge: `removable_k1` (Corollary 8.2: every link L_t, t >= f(e), is nonempty and connected; union-find), `removable_k` (Theorem 8.1 for general k, via the persistence of the link and Lemma 8.6), `removable_cone` (dominated edges); `reduce` removes edges by decreasing filtration value until nothing changes. |
| `reduction_experiments.py` | The experiments of Section 9: `python3 reduction_experiments.py 1` and `python3 reduction_experiments.py 2` write `results/results_k1.json` and `results/results_k2.json`. All random choices use a fixed seed. |
| `make_tables.py` | Writes the rows of Tables 1, 2 and 3 from the two JSON files into `results/table1.tex`, `results/table2.tex` and `results/table3.tex`. |
| `results/` | The JSON files and the table rows used in the paper. |

The experiments are not part of `run_all.py`. With k = 1 they take a few minutes; with k = 2 about half an hour,
and the expansion of the original filtrations needs about 7 GB of memory (the original filtration of the cube in
R^8 is not expanded; there `checked_original` is `false` and the comparison is with the edge-collapsed filtration).
Edge counts, simplex counts and persistence diagrams are deterministic; running times depend on the machine, so
`make_tables.py` applied to new JSON files reproduces Tables 1 and 2 exactly and Table 3 only approximately.

## How the checks prove things

* **Membership in I** is certified from the definition. A graph is accepted only if it reduces to K(1)
  by deletions (I1) of vertices whose neighborhoods are, recursively, accepted. Such a reduction is a
  sequence of I-contractible transformations. The certificate is sufficient but not necessary; it is
  used only to confirm membership, never to conclude non-membership.
* **Non-membership in I** is always derived from the easy direction of Theorem 2.3(a) (an I-contractible graph
  has a contractible clique complex). The scripts show either nonzero reduced homology, over Z or over F_2,
  or a nontrivial homomorphism from the fundamental group to a finite group.
* **Fundamental groups.** A labelling of the oriented edges by permutations whose product around every
  triangle is the identity (a flat connection) defines a homomorphism pi_1 -> S_m. The scripts check
  flatness triangle by triangle, then show the homomorphism is nontrivial (or non-abelian) by computing
  holonomies.
* **Homology over Z** is computed with an exact integer diagonal (Smith-type) reduction of the boundary
  matrices.

## Data

`data/examples.json` holds the graphs G_T, K0 (G0 = S^0 * K0 is built from it) and G'. Vertices are
integers; `names` gives their labels in the paper (`x1` = x_1, `r0q5` = q_5, `r1q5` = t_5, `r0c` = c,
`r1c` = d). The file also holds the presentations, the permutation labellings and the move sequences.

The heart graph and the graph of Ghosh and Ghosh are stored inside `check_heart_GG.py`; their edge lists were
transcribed from the figures of the original papers.

## Figures

`figures/` holds GeoGebra files: `trebol_desplegado.ggb` and `K0_desplegado.ggb` show the disks of the relators
of the presentations of the trefoil group and of the binary icosahedral group (the first one corresponds to Figure 1
of the paper); `trebol_grafica.ggb`, `G0_grafica.ggb` and `Gprima_grafica.ggb` contain the graphs G_T, G0 and G'
with every vertex drawn once.

## License

BSD 3-Clause License; see `LICENSE`. It covers the code, the data and the figures.
