"""Section 6.3 (Proposition 6.4, Remark 6.5): the graphs G' and G''."""
import json, sys
from common import *

E = json.load(open("data/examples.json")); K = E["K0"]; D = E["G_prime"]
n0 = K["n"]; V, W = D["v"], D["w"]
R = Report("Proposition 6.4: from G0 to G'")
G = {u: set(s) | {V, W} for u, s in graph(range(n0), K["edges"]).items()}
G[V] = set(range(n0)); G[W] = set(range(n0))
moves = D["moves_from_G0"]; legal = True; c = {}
for i, m in enumerate(moves):
    ok = apply_move(G, m); legal &= ok; c[m[0]] = c.get(m[0], 0) + 1
    if not ok: print("    illegal move", i, m); break
R(f"the {len(moves)} moves {c} from G0 are legal contractible transformations", legal and c == {"I4": 469, "I1": 18})
target = graph(D["vertices"], D["edges"])
R(f"they produce the stored graph G' ({len(target)} vertices, {len(D['edges'])} edges)",
  {u: G[u] for u in G} == target and (len(target), len(D["edges"])) == (45, 400))
Gp = target; Kp = set(Gp) - {V, W}
R("G' = S^0 * K' with S^0 = {v, w}: v, w are non-adjacent and adjacent to every vertex of K'",
  W not in Gp[V] and Gp[V] == Kp == Gp[W])
R(f"f-vector of Delta(K') is {f_vector(Gp, Kp)} = (43, 314, 429, 172, 15)", f_vector(Gp, Kp) == (43, 314, 429, 172, 15))
R(f"f-vector of Delta(G') is {f_vector(Gp)} = (45, 400, 1057, 1030, 359, 30)", f_vector(Gp) == (45, 400, 1057, 1030, 359, 30))
R("Delta(K') has trivial reduced integral homology", acyclic_Z(Gp, Kp))
vol = flat_connection(Gp, Kp, D["voltages_A5"], 5)
R("the A_5 edge labels define a homomorphism pi_1(Delta(K')) -> A_5", vol is not None)
R("this homomorphism is nontrivial: pi_1(Delta(K')) != 1, so K' = N(v) is not in I",
  vol is not None and homomorphism_is_nontrivial(Gp, Kp, vol, 5))
R("G' - v is a cone (apex w)", is_cone(Gp, set(Gp) - {V}))
bad = [u for u in Kp if acyclic_mod_p(Gp, Gp[u], 2)]
R("no vertex of G' is I-deletable: N(v) = N(w) = K' is not simply connected and, for u in K', "
  "N(u) has nonzero reduced F_2-homology", not bad)

R2 = Report("Remark 6.5: G'' = G' + 4 edges")
G2 = {u: set(s) for u, s in Gp.items()}; legal = True
for a, b in D["extra_edges_G_double_prime"]: legal &= apply_move(G2, ["I4", a, b])
R2(f"the 4 edges {D['extra_edges_G_double_prime']} are I4-gluable in G'", legal)
# extend the flat A_5 connection to the 4 new edges through a common neighbour, then re-check flatness
vol2 = dict(vol)
for a, b in D["extra_edges_G_double_prime"]:
    z = min(G2[a] & G2[b] & Kp); p = compose(vol2[(a, z)], vol2[(z, b)]); vol2[(a, b)] = p; vol2[(b, a)] = inverse(p)
lab = [[a, b, list(vol2[(a, b)])] for a in Kp for b in G2[a] & Kp if a < b]
fl = flat_connection(G2, Kp, lab, 5)
R2("K'' = G'' - {v, w} still has a nontrivial homomorphism pi_1 -> A_5", fl is not None and homomorphism_is_nontrivial(G2, Kp, fl, 5))
non = [(a, b) for a in G2 for b in G2 if a < b and b not in G2[a]]
acyc = [(a, b) for a, b in non if acyclic_mod_p(G2, G2[a] & G2[b], 2)]
R2(f"of the {len(non)} non-edges of G'', the only one with F_2-acyclic common neighbourhood is "
   f"{{v, w}}, whose common neighbourhood K'' is not simply connected: no edge is I-gluable", acyc == [(V, W)])
bad2 = [u for u in Kp if acyclic_mod_p(G2, G2[u], 2)]
R2("no vertex of G'' is I-deletable", not bad2)
sys.exit(0 if R.ok and R2.ok else 1)
