# Links and vertex deletions in contractible flag complexes: computer verification

Computer checks for the paper

> M.-E. Frías-Armenta, *Links and vertex deletions in contractible flag complexes*.

Every statement the paper attributes to a computer is checked here.

## Requirements

* Python 3.8 or later. Only the standard library is used.
* `networkx` is needed only for `check_small_graphs.py` (Proposition 7.1).

## Usage

```
git clone https://github.com/Geometric-and-Combinatorial-Structures/flag-complexes-links-deletions.git
cd flag-complexes-links-deletions
pip install -r requirements.txt   # only needed for check_small_graphs.py
python3 run_all.py               # everything (about 4 minutes)
python3 run_all.py --skip-small  # everything except the exhaustive search (about 1 minute)
```

Each script prints one line per check, `[OK]` or `[FAIL]`, and exits with status 0 only if every
check passes.

| Script | Paper | What it checks |
|---|---|---|
| `check_presentation_graphs.py` | Lemma 4.1 | Rebuilds Gamma(P_T) and Gamma(P_I) from the presentations; they equal the stored graphs; the clique complex is exactly the subdivided presentation complex; vertex, edge and triangle counts. |
| `check_GT.py` | Proposition 6.1, Remark 6.2 | N(v) is an induced 4-cycle; f-vector and integral homology of Delta(G_T); the 82 moves of Remark 6.2 are legal and end in a cone; Delta(G_T - v) has the homology of a circle; a flat S_3 connection with non-commuting holonomies. |
| `check_K0_G0.py` | Proposition 6.3 | f-vectors and integral homology of Delta(K0) and Delta(G0); a flat A_5 connection on K0 with nontrivial holonomy; G0 - v is a cone. |
| `check_Gprime.py` | Proposition 6.4, Remark 6.5 | The 487 moves from G0 to G' are legal and produce the stored G'; G' = S^0 * K'; Delta(K') is integrally acyclic; a flat A_5 connection on K' induces a nontrivial homomorphism of pi_1; no vertex of G' is I-contractible; the 4 extra edges of G'' are I-gluable and G'' has no I-contractible vertex and no I-gluable edge. |
| `check_heart_GG.py` | Section 7 | The heart graph of Frías-Armenta (13 vertices) and the graph of Ghosh and Ghosh (11 vertices): the number of gluable pairs (25 of 42 and 8 of 24), none of them at vertex 1; 42 and 24 successive I4 gluings are legal and end in K(13) and K(11). |
| `check_small_graphs.py` | Proposition 7.1 | Exhaustive search over all graphs on at most 9 vertices. |

The folder `edge_reduction/` is not part of the paper: it holds an implementation of a homological criterion for
removing edges from flag filtrations (due to S. Pritam, arXiv:2609.28160), with tests and experiments. See
`edge_reduction/README.md`.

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
