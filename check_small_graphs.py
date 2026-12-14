"""Section 10 (Proposition 10.1): every non-complete graph in I with at most 9 vertices has an
I-gluable pair of non-adjacent vertices.

Requires networkx (graph atlas and isomorphism test).  Runtime: a few minutes.

Method: all graphs with <= 7 vertices are taken from the networkx atlas; graphs with 8 vertices
are generated up to isomorphism as one-vertex extensions of 7-vertex graphs; all 2^8 one-vertex
extensions of every 8-vertex graph (labelled) are tested on 9 vertices.  A graph is *tested* when
it is connected, non-complete, and its clique complex has Euler characteristic 1 and zero reduced
homology over F_2 and F_3 (necessary conditions for membership in I).  For each tested graph we
look for non-adjacent a, b with N(a,b) nonempty and certified in I (reducible to a point by
I1-deletions with recursively certified links)."""
import sys, time
import networkx as nx
from networkx.generators.atlas import graph_atlas_g

def bits(m):
    while m:
        b = m & -m; yield b.bit_length() - 1; m ^= b
def pc(m): return bin(m).count("1")

class BG:
    def __init__(s, adj): s.adj = adj; s.n = len(adj); s.memo = {}
    def cliques(s, mask):
        out = {}; adj = s.adj
        def rec(cur, size, cand):
            out.setdefault(size, []).append(cur); c = cand
            while c:
                b = c & -c; v = b.bit_length() - 1; c ^= b
                rec(cur | b, size + 1, cand & adj[v] & ~((b << 1) - 1))
        for v in bits(mask): rec(1 << v, 1, mask & adj[v] & ~((2 << v) - 1))
        return out
    def connected(s, mask):
        if not mask: return False
        seen = fr = mask & -mask
        while fr:
            nx_ = 0
            for v in bits(fr): nx_ |= s.adj[v] & mask
            fr = nx_ & ~seen; seen |= nx_
        return seen == mask
    def euler(s, mask): return sum((-1) ** (k - 1) * len(v) for k, v in s.cliques(mask).items())
    def betti(s, mask, p):
        cl = s.cliques(mask); K = max(cl); idx = {k: {c: i for i, c in enumerate(cl[k])} for k in cl}; rk = {}
        for k in range(2, K + 1):
            piv = {}; r = 0
            for c in cl[k]:
                x = {}
                for j, v in enumerate(bits(c)): x[idx[k - 1][c ^ (1 << v)]] = (-1) ** j % p
                while x:
                    h = max(x)
                    if h in piv:
                        f = x[h]
                        for i, val in piv[h].items():
                            nv = (x.get(i, 0) - f * val) % p
                            if nv: x[i] = nv
                            else: x.pop(i, None)
                    else:
                        inv = pow(x[h], p - 2, p); piv[h] = {i: val * inv % p for i, val in x.items()}; r += 1; break
            rk[k] = r
        return [len(cl[k]) - (rk[k] if k >= 2 else 1) - rk.get(k + 1, 0) for k in range(1, K + 1)]
    def in_I(s, mask):
        m = s.memo
        if mask in m: return m[mask]
        k = pc(mask)
        if k == 0: r = False
        elif k == 1: r = True
        elif any((s.adj[v] | (1 << v)) & mask == mask for v in bits(mask)): r = True
        elif not s.connected(mask) or s.euler(mask) != 1: r = False
        else: r = any(s.in_I(s.adj[v] & mask) and s.in_I(mask ^ (1 << v)) for v in bits(mask))
        m[mask] = r; return r

def tested(adj):
    n = len(adj); full = (1 << n) - 1
    if all(pc(a) == n - 1 for a in adj): return None
    g = BG(adj)
    if not g.connected(full) or g.euler(full) != 1: return None
    if any(g.betti(full, 2)) or any(g.betti(full, 3)): return None
    return g

def has_gluable_pair(g):
    for a in range(g.n):
        for b in range(a + 1, g.n):
            if not (g.adj[a] >> b) & 1:
                N = g.adj[a] & g.adj[b]
                if N and g.in_I(N): return True
    return False

def main():
    t = time.time(); bad = 0; tested_count = {}
    small = {}
    for H in graph_atlas_g():
        n = H.number_of_nodes()
        if n < 2: continue
        adj = [0] * n
        for a, b in H.edges(): adj[a] |= 1 << b; adj[b] |= 1 << a
        small.setdefault(n, []).append(adj)
    for n in sorted(small):
        for adj in small[n]:
            g = tested(adj)
            if g:
                tested_count[n] = tested_count.get(n, 0) + 1
                if not has_gluable_pair(g): bad += 1; print("  counterexample:", n, adj)
        print(f"  n = {n}: {len(small[n])} graphs, {tested_count.get(n,0)} tested", flush=True)
    def key(adj, n):
        deg = [pc(a) for a in adj]
        return tuple(sorted((deg[v], tuple(sorted(deg[u] for u in bits(adj[v])))) for v in range(n)))
    def to_nx(adj, n):
        H = nx.Graph(); H.add_nodes_from(range(n))
        H.add_edges_from((v, u) for v in range(n) for u in bits(adj[v]) if u > v); return H
    buckets = {}; g8 = []
    for adj in small[7]:
        for S in range(1 << 7):
            a2 = [adj[v] | (((S >> v) & 1) << 7) for v in range(7)] + [S]
            H = to_nx(a2, 8); lst = buckets.setdefault(key(a2, 8), [])
            if not any(nx.is_isomorphic(H, H2) for H2 in lst):
                lst.append(H); g8.append(a2)
    c8 = 0
    for a2 in g8:
        g = tested(a2)
        if g:
            c8 += 1
            if not has_gluable_pair(g): bad += 1; print("  counterexample:", 8, a2)
    print(f"  n = 8: {len(g8)} graphs up to isomorphism, {c8} tested", flush=True)
    c9 = 0; lab = 0
    for adj in g8:
        for S in range(1 << 8):
            a2 = [adj[v] | (((S >> v) & 1) << 8) for v in range(8)] + [S]; lab += 1
            g = tested(a2)
            if g:
                c9 += 1
                if not has_gluable_pair(g): bad += 1; print("  counterexample:", 9, a2)
    print(f"  n = 9: {lab} labelled graphs, {c9} tested", flush=True)
    ok = bad == 0 and len(g8) == 12346 and lab == 3160576
    print(("  [OK]   " if ok else "  [FAIL] ") +
          f"every tested graph has an I-gluable pair ({bad} exceptions; {time.time()-t:.0f} s)")
    return ok

if __name__ == "__main__":
    print("\n== Proposition 10.1: graphs with at most 9 vertices")
    sys.exit(0 if main() else 1)
