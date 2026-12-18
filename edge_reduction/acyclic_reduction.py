"""Edge reduction of flag filtrations by acyclic links.

The criterion is the one of S. Pritam, Homological trimming and regularity of filtrations via local obstruction
modules, arXiv:2609.28160 (Theorem 4.2 and Corollary 4.3, for edges of flag filtrations); this is an independent
implementation.

A flag filtration is a graph with a value f on vertices and edges (f(edge) >= f(endpoints)).
Removing an edge e = {a,b} leaves the persistent homology in degrees <= k unchanged (over a field) if,
for every t >= f(e), the link L_t of e at time t (the clique complex of the common neighbourhood of a and b
in the graph at time t) has vanishing reduced homology in degrees -1, ..., k-1.
For k = 1 this says: L_t is nonempty and connected for every t >= f(e).

Requires GUDHI (pip install gudhi).
"""
import gudhi

class FlagFiltration:
    def __init__(self, fv, fe):
        # fv: {v: value}; fe: {(a,b): value}
        self.fv = dict(fv)
        self.adj = {v: {} for v in fv}
        for (a, b), t in fe.items():
            self.adj[a][b] = t; self.adj[b][a] = t
    def edges(self):
        return [(a, b, t) for a in self.adj for b, t in self.adj[a].items() if a < b]
    def remove(self, a, b):
        del self.adj[a][b]; del self.adj[b][a]
    def simplex_tree(self, maxdim):
        st = gudhi.SimplexTree()
        for v, t in self.fv.items(): st.insert([v], t)
        for a, b, t in self.edges(): st.insert([a, b], t)
        st.expansion(maxdim); return st

    def link_events(self, a, b):
        """vertices and edges of the common neighbourhood, with the time at which they enter the link"""
        Aa, Ab = self.adj[a], self.adj[b]
        W = {w: max(Aa[w], Ab[w], self.fv[w]) for w in (Aa.keys() & Ab.keys())}
        E = []
        for w, tw in W.items():
            for x, twx in self.adj[w].items():
                if x in W and w < x:
                    E.append((max(tw, W[x], twx), w, x))
        return W, E

    # ---------------------------------------------------------------- criteria
    def removable_k1(self, a, b):
        """L_t nonempty and connected for all t >= f(e)   (union-find)"""
        fe = self.adj[a][b]; W, E = self.link_events(a, b)
        if not W: return False
        ev = [(t, 0, w, None) for w, t in W.items()] + [(t, 1, w, x) for t, w, x in E]
        ev.sort(key=lambda z: (z[0], z[1]))
        parent = {}; comps = 0
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]; x = parent[x]
            return x
        i, n = 0, len(ev)
        # process everything up to f(e), then check after each later batch of equal times
        while i < n and ev[i][0] <= fe:
            t, kind, w, x = ev[i]; i += 1
            if kind == 0: parent[w] = w; comps += 1
            else:
                rw, rx = find(w), find(x)
                if rw != rx: parent[rw] = rx; comps -= 1
        if comps != 1: return False
        while i < n:
            t0 = ev[i][0]
            while i < n and ev[i][0] == t0:
                t, kind, w, x = ev[i]; i += 1
                if kind == 0: parent[w] = w; comps += 1
                else:
                    rw, rx = find(w), find(x)
                    if rw != rx: parent[rw] = rx; comps -= 1
            if comps != 1: return False
        return True

    def removable_cone(self, a, b):
        """L_t is a cone (the edge is dominated) for all t >= f(e): homotopy-preserving and strictest"""
        fe = self.adj[a][b]; W, E = self.link_events(a, b)
        if not W: return False
        times = sorted({fe} | {t for t in W.values() if t > fe} | {t for t, _, _ in E if t > fe})
        for t in times:
            Vt = [w for w, tw in W.items() if tw <= t]
            if not Vt: return False
            deg = dict.fromkeys(Vt, 0)
            for te, w, x in E:
                if te <= t: deg[w] += 1; deg[x] += 1
            if max(deg.values()) != len(Vt) - 1: return False
        return True

    def removable_k(self, a, b, k):
        """reduced homology of L_t vanishes in degrees <= k-1 for all t >= f(e), via persistence of the link"""
        fe = self.adj[a][b]; W, E = self.link_events(a, b)
        if not W: return False
        if len(W) == 1: return next(iter(W.values())) <= fe   # a point is acyclic (GUDHI gives no bars for a lone vertex)
        st = gudhi.SimplexTree()
        for w, t in W.items(): st.insert([w], t)
        for t, w, x in E: st.insert([w, x], t)
        st.expansion(k)
        st.compute_persistence(homology_coeff_field=2, min_persistence=0, persistence_dim_max=True)
        ess = 0
        for dim in range(k):
            for bth, dth in st.persistence_intervals_in_dimension(dim):
                if dth == float('inf'):
                    if dim == 0 and bth <= fe and ess == 0: ess = 1
                    else: return False
                elif dth > fe and dth > bth: return False
        return ess == 1

def reduce(F, rule, order="desc", passes=None):
    """remove edges satisfying `rule`, scanning edges by decreasing (or increasing) filtration value,
    repeating until a pass removes nothing (or `passes` passes)."""
    removed = 0; p = 0
    while True:
        p += 1; changed = 0
        for a, b, t in sorted(F.edges(), key=lambda z: -z[2] if order == "desc" else z[2]):
            if b in F.adj[a] and rule(a, b):
                F.remove(a, b); changed += 1
        removed += changed
        if changed == 0 or (passes and p >= passes): return removed, p
