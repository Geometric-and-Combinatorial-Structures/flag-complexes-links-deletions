"""Section 6.1 (Proposition 6.1, Remark 6.2): the graph G_T."""
import json, sys
from common import *

D = json.load(open("data/examples.json"))["G_T"]
R = Report("Proposition 6.1 and Remark 6.2: the graph G_T")
n, v = D["n"], D["v"]; adj = graph(range(n), D["edges"])
R(f"G_T has {n} vertices and {len(D['edges'])} edges", (n, len(D["edges"])) == (33, 108))
Nv = adj[v]
R("N(v) is an induced 4-cycle (the loop x)",
  sorted(Nv) == sorted(D["loop_x"]) and len(Nv) == 4 and all(len(adj[u] & Nv) == 2 for u in Nv))
R(f"f-vector of Delta(G_T) is {f_vector(adj)} = (33, 108, 76)", f_vector(adj) == (33, 108, 76))
R("Delta(G_T) has trivial reduced integral homology", acyclic_Z(adj))
# Remark 6.2: replay the 82 moves
A = {u: set(s) for u, s in adj.items()}; legal = True; counts = {}
for m in D["moves"]:
    legal &= apply_move(A, m); counts[m[0]] = counts.get(m[0], 0) + 1
R(f"the {len(D['moves'])} moves {counts} are legal contractible transformations", legal and len(D["moves"]) == 82)
c = D["apex_of_final_cone"]
R(f"the final graph ({len(A)} vertices) is a cone with apex {D['names'][c]}, hence G_T is in I",
  c in A and set(A) - {c} <= A[c])
X = [u for u in range(n) if u != v]
H = reduced_homology_Z(adj, X)
R(f"Delta(G_T - v) has the integral homology of a circle: {H}", H[0] == (0, []) and H[1] == (1, []) and
  all(r == 0 and not t for r, t in H[2:]))
vol = flat_connection(adj, X, D["voltages_S3"], 3)
R("the S_3 edge labels define a homomorphism pi_1(Delta(G_T - v)) -> S_3", vol is not None)
if vol:
    hx, hy = holonomy(vol, D["loop_x"], 3), holonomy(vol, D["loop_y"], 3)
    R(f"holonomies of the loops x and y, {hx} and {hy}, do not commute: pi_1 is non-abelian",
      compose(hx, hy) != compose(hy, hx))
sys.exit(0 if R.ok else 1)
