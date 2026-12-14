"""Section 6.2 (Proposition 6.3): the graphs K0 and G0 = S^0 * K0."""
import json, sys
from common import *

D = json.load(open("data/examples.json"))["K0"]
R = Report("Proposition 6.3: the graph K0")
n = D["n"]; adj = graph(range(n), D["edges"])
R(f"f-vector of Delta(K0) is {f_vector(adj)} = (61, 216, 156)", f_vector(adj) == (61, 216, 156))
R("Delta(K0) has trivial reduced integral homology", acyclic_Z(adj))
vol = flat_connection(adj, range(n), D["voltages_A5"], 5)
R("the A_5 edge labels define a homomorphism pi_1(Delta(K0)) -> A_5", vol is not None and
  all(sum(1 for i in range(5) for j in range(i) if p[j] > p[i]) % 2 == 0 for _, _, p in D["voltages_A5"]))
if vol:
    ha = holonomy(vol, D["loop_a"], 5)
    R(f"holonomy of the loop a is {ha} != id: pi_1(Delta(K0)) is nontrivial", ha != tuple(range(5)))
R2 = Report("Proposition 6.3: the graph G0 = S^0 * K0")
G = {u: set(s) | {n, n + 1} for u, s in adj.items()}; G[n] = set(range(n)); G[n + 1] = set(range(n))
R2(f"G0 has {len(G)} vertices and {sum(map(len, G.values()))//2} edges", (len(G), sum(map(len, G.values())) // 2) == (63, 338))
R2(f"f-vector of Delta(G0) is {f_vector(G)} = (63, 338, 588, 312)", f_vector(G) == (63, 338, 588, 312))
R2("Delta(G0) has trivial reduced integral homology", acyclic_Z(G))
R2("G0 - v is a cone (apex w)", is_cone(G, set(G) - {n}))
sys.exit(0 if R.ok and R2.ok else 1)
