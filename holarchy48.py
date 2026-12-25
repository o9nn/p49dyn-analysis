#!/usr/bin/env python3
"""48 = every way to nest 6 patterns under 1 Source. Exact enumeration, stdlib only.

python3 holarchy48.py             check every count
python3 holarchy48.py --markdown  print the tables used in definitive-11-to-48-mapping.md
"""
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import factorial, prod

# rooted tree = sorted tuple of child trees; () is a leaf
@lru_cache(None)
def forests(n):
    """multisets of rooted trees with n nodes in total"""
    if n == 0: return ((),)
    out = set()
    for k in range(1, n + 1):
        for t in trees(k):
            for f in forests(n - k): out.add(tuple(sorted(f + (t,))))
    return tuple(sorted(out))
@lru_cache(None)
def trees(n): return forests(n - 1)

size   = lambda t: 1 + sum(map(size, t))
height = lambda t: 1 + max(map(height, t)) if t else 0
leaves = lambda t: sum(map(leaves, t)) if t else 1
aut    = lambda t: prod(factorial(m) * aut(c)**m for c, m in Counter(t).items())
show   = lambda t: "(" + "".join(map(show, t)) + ")"

def adjacency(t):
    adj, n = defaultdict(set), [0]
    def go(t, p):
        i = n[0]; n[0] += 1; adj[i]
        if p is not None: adj[i].add(p); adj[p].add(i)
        for c in t: go(c, i)
    go(t, None); return adj
def root_at(adj, v, p=None): return tuple(sorted(root_at(adj, w, v) for w in adj[v] if w != p))
def rootings(t): a = adjacency(t); return [root_at(a, v) for v in a]
def edge_orbits(t):
    a = adjacency(t)
    return len({tuple(sorted((root_at(a, u, v), root_at(a, v, u)))) for u in a for v in a[u]})

nest   = lambda t: (t,)                      # enclose the whole thing
beside = lambda t: tuple(sorted(t + ((),)))  # set one new atom next to its parts

# --- the 11 free trees, node 0..6, as numbered in definitive-11-to-48-mapping.md
FREE = {
    "F1":  ("Path",                   "01 12 23 34 45 56"),
    "F2":  ("5-chain + end fork",     "01 12 23 34 45 46"),
    "F3":  ("Spider, arms 2,2,2",     "01 12 23 34 25 56"),
    "F4":  ("Spider, arms 1,2,3",     "01 12 23 24 45 56"),
    "F5":  ("Caterpillar, 3 legs",    "01 12 23 04 15 26"),
    "F6":  ("4-star + 2-tail",        "01 12 23 34 15 16"),
    "F7":  ("4-star, 2 arms extended", "01 12 23 34 25 26"),
    "F8":  ("Double star",            "01 02 03 04 45 46"),
    "F9":  ("Double fork",            "01 12 23 34 35 16"),
    "F10": ("5-star + 1",             "01 12 13 14 45 16"),
    "F11": ("6-star",                 "01 02 03 04 05 06"),
}
KINDS = ("Objective", "Subjective", "Coordination")
def kind(t):
    """Open (root has a leaf child), closed (root has one child), bridge (neither)."""
    return "Objective" if () in t else "Subjective" if len(t) == 1 else "Coordination"
def catalogue():
    """id, name, edges, max degree, diameter, |Aut|, [(orbit, rooted tree)]"""
    for i, (name, spec) in FREE.items():
        a = defaultdict(set)
        for u, v in spec.split(): a[int(u)].add(int(v)); a[int(v)].add(int(u))
        orbits = defaultdict(list)
        for v in range(7): orbits[root_at(a, v)].append(v)
        t, o = next(iter(orbits.items()))
        yield (i, name, spec, max(map(len, a.values())), max(map(height, orbits)),
               aut(t) * len(o), [(o, t) for t, o in orbits.items()])
def markdown():
    rows = list(catalogue())
    print("| ID | Name | Edges | Max Degree | Diameter | Automorphism Order |\n|----|------|-------|------------|----------|--------------------|")
    for i, name, spec, d, dia, a, _ in rows:
        print(f"| {i} | {name} | {' '.join(e[0]+'-'+e[1] for e in spec.split())} | {d} | {dia} | {a} |")
    print("\n| Free Tree | Vertices | Aut order | Orbits (vertex sets) | Rooted Trees |\n|-----------|----------|-----------|----------------------|--------------|")
    for i, name, *_, a, orb in rows:
        print(f"| {i} ({name}) | 7 | {a} | {' '.join('{'+','.join(map(str,o))+'}' for o, _ in orb)} | {len(orb)} |")
    print("| **Total** | | | | **48** |")
    print("\n| Free Tree | Objective | Subjective | Coordination | Total |\n|-----------|-----------|------------|--------------|-------|")
    tot = Counter()
    for i, name, *_, orb in rows:
        c = Counter(kind(t) for _, t in orb); tot += c
        print(f"| {i} ({name}) | {' | '.join(str(c[k]) for k in KINDS)} | {len(orb)} |")
    print(f"| **Total** | {' | '.join(f'**{tot[k]}**' for k in KINDS)} | **48** |")
    print("\n| ID | Source Free Tree | Root Vertices | Nesting | Classification | ISR Mode |\n|----|------------------|---------------|---------|----------------|----------|")
    mode, n = dict(zip(KINDS, ("Secondness", "Firstness", "Thirdness"))), 0
    for i, name, *_, orb in rows:
        for o, t in orb:
            n += 1; print(f"| {n} | {i} ({name}) | {', '.join(map(str,o))} | `{show(t)}` | {kind(t)} | {mode[kind(t)]} |")

if __name__ == "__main__":
    if "--markdown" in sys.argv: markdown(); sys.exit()
    listed = [t for *_, orb in catalogue() for _, t in orb]
    assert len(listed) == 48 and set(listed) == set(trees(7))
    assert Counter(map(kind, listed)) == dict(Objective=20, Subjective=20, Coordination=8)
    print("rooted", [len(trees(n)) for n in range(1, 11)])
    T = trees(7)
    free = defaultdict(set)
    for t in T: free[min(rootings(t))].add(t)
    print("free", len(free), "orbit counts", sorted(map(len, free.values())))
    for k, v in sorted(free.items(), key=lambda kv: -len(kv[1])):
        a = adjacency(k); r = Counter(root_at(a, x) for x in a); c = next(iter(r))
        full = aut(c) * r[c]
        print("  deg", sorted(map(len, a.values()), reverse=True), "|Aut|", full, "orbits", len(v), "edge-orbits", edge_orbits(k), "e.g.", show(k))
    print("edge orbits total", sum(map(edge_orbits, free)))
    print("labelled, Source as root: sum 6!/|Aut| =", sum(factorial(6)//aut(t) for t in T), "= 7^5 =", 7**5)
    for n in range(3, 11):
        N = {nest(t) for t in trees(n-1)}; B = {beside(t) for t in trees(n-1)}
        C = set(trees(n)) - N - B
        assert not N & B and all(len(t) > 1 and () not in t for t in C)
        print(f"n={n}: {len(trees(n))} = {len(N)} + {len(B)} + {len(C)}")
        if n in (6, 7): print("   bridges", [show(t) for t in sorted(C)])
    two = [set(map(f, map(g, trees(5)))) for f, g in product((nest, beside), repeat=2)]
    print("two-step images of 9:", [len(s) for s in two], "union", len(set.union(*two)), "rest", 48-len(set.union(*two)))
    for name, f in dict(rootdeg=len, height=height, leaves=leaves).items():
        print(name, sorted(Counter(map(f, T)).items()))
    # arithmetic
    assert 3+9+9+27 == 48 and (1+6)**2 == 49 == 1+3+9+9+27 and 6*(6+36) == 252
    W = [w for w in product(range(7), repeat=3) if w[0] and w[2]]
    print("6*7*6 words", len(W), "middle=source", sum(w[1]==0 for w in W), "else", sum(w[1]!=0 for w in W))
    print("1+6+36+216 =", 1+6+36+216, " 7^3 =", 7**3)
