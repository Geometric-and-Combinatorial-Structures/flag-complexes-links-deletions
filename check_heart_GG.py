"""Section 10: the heart graph of [F] (13 vertices) and the graph of Ghosh-Ghosh [GG] (11 vertices)
satisfy conjecture (C1) of Section 10: each reaches the complete graph by I-contractible edge gluings (I4).
Edge lists were transcribed from the figures of [F] and [GG]."""
import sys
from common import graph, in_I, Report

HEART = ("1-10 1-13 1-5 1-2 1-4 1-3 1-6 1-7 10-4 10-11 10-3 10-9 3-9 3-2 9-2 9-8 4-5 4-11 11-5 11-12 5-12 5-6 "
         "12-6 12-13 6-13 2-8 2-7 7-8 7-13 8-13 4-9 10-8 10-12 11-13 12-7 9-13")
HEART_SEQ = ("2-5 2-6 2-10 1-8 1-9 2-4 2-11 3-4 3-5 3-6 3-7 3-8 3-11 4-6 4-7 4-8 5-8 5-9 5-10 1-12 1-11 2-12 2-13 "
             "3-12 3-13 4-12 4-13 5-7 5-13 6-7 6-8 6-9 6-10 6-11 7-9 7-10 7-11 8-11 8-12 9-11 9-12 10-13")
GG = ("1-2 1-3 1-4 1-5 1-6 1-7 2-3 2-4 3-5 3-9 4-6 4-11 5-7 5-8 5-9 6-7 6-10 6-11 7-8 7-10 8-9 10-11 "
      "8-10 2-9 2-11 9-10 8-11 6-9 5-11 4-8 3-10")
GG_SEQ = "2-7 3-4 5-10 1-10 1-9 1-11 1-8 2-5 2-6 2-8 2-10 3-6 3-7 3-8 3-11 4-5 4-7 4-9 4-10 5-6 6-8 7-9 7-11 9-11"
def pairs(s): return [tuple(map(int, e.split('-'))) for e in s.split()]

def check(label, n, edges, seq, v, expected_gluable):
    R = Report(f"Section 10: {label}")
    adj = graph(range(1, n + 1), pairs(edges))
    non = [(a, b) for a in adj for b in adj if a < b and b not in adj[a]]
    glu = [(a, b) for a, b in non if in_I(adj, adj[a] & adj[b])]
    R(f"{n} vertices, {len(pairs(edges))} edges, {len(non)} non-adjacent pairs, {len(glu)} of them gluable", len(glu) == expected_gluable)
    R(f"no gluable pair contains the vertex {v}", not any(v in p for p in glu))
    legal = True
    for a, b in pairs(seq):
        legal &= b not in adj[a] and in_I(adj, adj[a] & adj[b]); adj[a].add(b); adj[b].add(a)
    R(f"{len(pairs(seq))} successive I4 gluings are legal and end in K({n})", legal and all(len(adj[u]) == n - 1 for u in adj))
    return R.ok

if __name__ == "__main__":
    ok = check("heart graph of [F]", 13, HEART, HEART_SEQ, 1, 25) & check("graph of [GG]", 11, GG, GG_SEQ, 1, 8)
    sys.exit(0 if ok else 1)
