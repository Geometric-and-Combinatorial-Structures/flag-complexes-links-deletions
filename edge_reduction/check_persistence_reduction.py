"""Tests of acyclic_reduction.py: removing edges whose links are acyclic in degrees <= k-1
leaves the persistence diagrams in degrees <= k unchanged.

On 300 random Vietoris-Rips filtrations of small point sets, and for three variants of the hypothesis
(k = 1 by union-find, k = 2 by persistence of the link, and the cone/dominated-edge condition), the reduction is
applied and the persistence diagrams over F_2 are compared before and after. Then the union-find test for k = 1
is compared with the general test based on the persistence of the link, edge by edge, on 200 further filtrations.

Requires GUDHI (pip install gudhi). Takes a few seconds.
"""
import random, math, itertools, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from acyclic_reduction import FlagFiltration, reduce
from common import Report

def diagrams(F, k):
    st = F.simplex_tree(k + 1)
    st.compute_persistence(homology_coeff_field=2, min_persistence=0, persistence_dim_max=True)
    return {d: sorted((round(b, 9), round(e, 9) if e != float('inf') else e)
                      for b, e in st.persistence_intervals_in_dimension(d) if e - b > 1e-12)
            for d in range(k + 1)}

R = Report("Reductions by acyclic links preserve persistence diagrams")
bad = {"k1": 0, "k2": 0, "cone": 0}; removed = {"k1": 0, "k2": 0, "cone": 0}
for seed in range(300):
    rnd = random.Random(seed); n = rnd.randint(6, 14)
    pts = [(rnd.random(), rnd.random(), rnd.random() * rnd.choice([0, 1])) for _ in range(n)]
    r = rnd.uniform(0.3, 0.8)
    fv = {i: 0.0 for i in range(n)}
    fe = {(i, j): math.dist(pts[i], pts[j]) for i, j in itertools.combinations(range(n), 2)
          if math.dist(pts[i], pts[j]) <= r}
    for k, name in ((1, "k1"), (2, "k2"), (1, "cone")):
        F = FlagFiltration(fv, fe); D0 = diagrams(F, k)
        rule = {"k1": F.removable_k1, "k2": (lambda a, b, F=F: F.removable_k(a, b, 2)), "cone": F.removable_cone}[name]
        rem, _ = reduce(F, rule); removed[name] += rem
        if diagrams(F, k) != D0: bad[name] += 1
R(f"k = 1 (union-find): 300 filtrations, {removed['k1']} edges removed, diagrams in degrees <= 1 unchanged",
  bad["k1"] == 0)
R(f"k = 2 (link persistence): 300 filtrations, {removed['k2']} edges removed, diagrams in degrees <= 2 unchanged",
  bad["k2"] == 0)
R(f"cone links (dominated edges): 300 filtrations, {removed['cone']} edges removed, diagrams in degrees <= 1 unchanged",
  bad["cone"] == 0)

R2 = Report("The union-find test agrees with the general test for k = 1")
dis = tot = 0
for seed in range(200):
    rnd = random.Random(1000 + seed); n = rnd.randint(6, 14)
    pts = [(rnd.random(), rnd.random()) for _ in range(n)]
    fe = {(i, j): math.dist(pts[i], pts[j]) for i, j in itertools.combinations(range(n), 2)
          if math.dist(pts[i], pts[j]) <= 0.6}
    F = FlagFiltration({i: 0.0 for i in range(n)}, fe)
    for a, b, t in F.edges():
        tot += 1
        if F.removable_k1(a, b) != F.removable_k(a, b, 1): dis += 1
R2(f"{tot} edges of 200 filtrations, {dis} disagreements", dis == 0)
sys.exit(0 if R.ok and R2.ok else 1)
