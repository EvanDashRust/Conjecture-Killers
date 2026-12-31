"""Finite controls for compact_exterior.md. Standard library only.

The local random graphs test the separation, disjointness and monotonicity
claims without requiring the degree, order or cycle assumptions.
"""
from itertools import combinations
from random import Random
from collections import Counter

def edge(G, a, b):
    assert a != b
    G.setdefault(a, set()).add(b)
    G.setdefault(b, set()).add(a)

def search(G, x, forbid=(), goals=None):
    ban = set(forbid)
    if x in ban:
        return set() if goals is None else None
    todo = [x]
    pred = {x: None}
    for u in todo:
        if goals is not None and u in goals:
            out = []
            while u is not None:
                out.append(u)
                u = pred[u]
            return out[::-1]
        for v in sorted(G.get(u, ())):
            if v not in pred and v not in ban:
                todo.append(v)
                pred[v] = u
    return set(todo) if goals is None else None

def gateway(G, P, Y, T):
    a, x = P[:2]
    sep = [j for j in range(1, len(P)) if
           not search(G, x, Y | {a, P[j]}, T - {a})]
    assert sep and sep[0] == 1
    k = max(sep)
    U = search(G, x, Y | {a, P[k]})
    return k, U, set(sep)

def build(rng):
    n = rng.choice([4, 5, 6])
    G = {}
    T = set(range(n))
    pos = n
    links = {}
    through = {}
    for a, b in combinations(range(n), 2):
        pts = {a, b}
        for turn in range(1 + rng.randrange(2)):
            r = rng.randrange(2, 7)
            P = [a] + list(range(pos, pos+r)) + [b]
            pos += r
            pts.update(P)
            for u,v in zip(P,P[1:]):
                edge(G,u,v)
            if turn == 0:
                through[(a,b)] = P
            if rng.random() < .4:
                i = rng.randrange(len(P)-1)
                edge(G, P[i], pos)
                edge(G, pos, P[i+1])
                pts.add(pos)
                pos += 1
        links[(a,b)] = pts
    core = set(G)
    B = {v:set(G[v]) for v in G}
    aux = set(range(pos,pos+rng.randrange(1,14)))
    old = sorted(core)
    for j in sorted(aux):
        for _ in range(1 + rng.randrange(4)):
            edge(G,j,rng.choice(old))
        old.append(j)
    for _ in range(rng.randrange(24)):
        u,v = rng.sample(old,2)
        edge(G,u,v)
    Y = set(rng.sample(sorted(aux), rng.randrange(len(aux)+1)))
    matching = [(a,a+1) for a in range(0,n-1,2)]
    return G,B,T,core,links,through,Y,matching

def run():
    rng = Random(20261231)
    count = Counter()
    for _ in range(1200):
        G,B,T,core,links,through,Y,matching = build(rng)
        rows = []
        for sides in matching:
            P = through[sides][:]
            if rng.randrange(2):
                P.reverse()
            a,x,b = P[0],P[1],P[-1]
            k,U,old = gateway(G,P,Y,T)
            v = P[k]
            count["records"] += 1
            if k > 1:
                count["nonempty"] += 1
            if k == len(P)-1:
                count["old_end"] += 1
            else:
                count["new_end"] += 1
            assert U & core <= links[sides] - {a,b}
            assert not U & (set(P[k:]) | T)
            assert set(P[1:k]) <= U
            assert not {w for u in U for w in G[u]} - U - {a,v} - Y
            witnesses = []
            for j in range(k+1,len(P)):
                R = search(G,x,Y|{a,P[j]},T-{a})
                stop = next(i for i,w in enumerate(R)
                            if w in (core - links[sides]) | {b})
                W = R[:stop+1]
                assert v in W
                W = W[W.index(v):]
                assert not set(W) & U
                assert P[j] not in W and a not in W
                witnesses.append(W)
                count["witnesses"] += 1
            # Menger test for two more anchors after fixing the prefix.
            if v != b:
                H = {u:set(B[u]) for u in core}
                for W in witnesses:
                    for u,w in zip(W,W[1:]):
                        edge(H,u,w)
                for w in P[k+1:]:
                    assert search(H,v,set(P[:k])|{w},T-{a})
                    count["fan_checks"] += 1
            rest = list(set(G) - set(P))
            Z = set(rng.sample(sorted(rest),min(5,len(rest))))
            U0 = T - Z
            U0 = {u for u in sorted(U0) if rng.randrange(2)} | {a,b}
            nk, NU, NS = gateway(G,P,Y|Z,U0)
            assert old <= NS
            assert nk <= k or len(NS) > len(old)
            rows.append((U, witnesses))
        for (X,A),(Z,Blist) in combinations(rows,2):
            assert not X & Z
            assert all(not G[u] & Z for u in X)
            assert not any(set(W) & Z for W in A)
            assert not any(set(W) & X for W in Blist)
            count["pair_checks"] += 1
        # Concatenation of former links through a lost anchor.
        P = through[0,1][:-1] + through[1,2]
        old = gateway(G,P,Y,T)[2]
        new = gateway(G,P,Y,T-{1})[2]
        assert old <= new and max(old) <= len(through[0,1])-1
        count["old_merger"] += 1

    phases = [(10,100),(300,800),(3000,9000)]
    for (u,v),(w,z) in zip(phases,phases[1:]):
        assert u-v < -50 and w-z < -v and -w < -2*u
    assert 150-20 > 100 and 1600-600 > 800
    assert 1700-8 > 1600
    assert 1800 > 1700+4 and 2100-1800 > 160
    assert 3000 > 2100 and 200-1 > 160
    for H in range(3,101):
        odd=H
        while odd % 2 == 0:
            odd//=2
        if odd == 1:
            continue
        residues = {pow(2,j,H) for j in range(500,500+H)}
        for k in range(32):
            Q = 2**k
            if 2*Q < H//odd:
                continue
            assert 2*Q%H in residues
            for a in [0] + ([H//2] if H%2==0 else []):
                for b in [0] + ([H//2] if H%2==0 else []):
                    for i in range(H):
                        j=(a+b-i)%H
                        assert (a+b+i+j+2*Q)%H in residues
                        count["residue_checks"]+=1
    for k,v in sorted(count.items()):
        print(k,v)

if __name__ == "__main__":
    run()
