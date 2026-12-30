"""Independent finite controls for six_types.md. Standard library."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random

DATA = {
    "P": ("01 12 23 34 40", "01234"),
    "X": ("01 12 23 34 40 25 56 60", "13456"),
    "R2": ("01 12 20 13 34 45 50", "2345"),
    "R4": ("01 12 20 13 34 45 50 46 63", "256"),
    "R5": ("01 12 20 13 34 45 50 26 64", "356"),
    "R6": ("01 12 20 13 34 45 50 56 67 73", "2467"),
}
MIN = dict(G={2,5}, A={2,5,6}, C={3,5,6}, D={4,5}, N={3,4}, R={4,5,6})
SPECIAL = {
    "P": {s:"G" for s in ("01", "12", "23", "34", "04")},
    "X": dict(zip("34 56 35 46 36 45".split(),"AACCDD")),
    "R2": {"34":"A","45":"A","24":"D"},
    "R6": {"67":"A","24":"D"},
}


def geometry():
    typ = {}
    for piece, (edges,sockets) in DATA.items():
        g = {v:set() for v in set(edges.replace(" ",""))}
        for a,b in edges.split():
            g[a].add(b)
            g[b].add(a)
        assert all(len(g[v]) == 3-(v in sockets) for v in g)
        for a,b in combinations(sockets,2):
            todo = [a]
            vals = set()
            while todo:
                path = todo.pop()
                if path[-1] == b:
                    vals.add(len(path))
                else:
                    todo.extend(path+n for n in g[path[-1]]-set(path))
            t = SPECIAL.get(piece,{}).get(a+b, "N" if {3,4} <= vals else "R")
            assert MIN[t] <= vals
            typ[piece,a+b] = t, vals
        if piece == "R6":
            for path in ('21056734','2056','437'):
                assert len(set(path))==len(path)
                assert all(v in g[u] for u,v in zip(path,path[1:]))
            assert set('2056').isdisjoint('437')
        for i in range(1,1<<len(g)):
            Z = {a for a in g if i & (1<<int(a))}
            if Z.isdisjoint(set(sockets)):
                assert sum(3-len(g[a]&Z) for a in Z)>=3
            if len(Z)<len(g):
                assert sum(len(g[a]-Z) for a in Z)>=2
    viable = []
    for a,b in product(typ,repeat=2):
        x,X=typ[a]
        y,Y=typ[b]
        if any(u+v in (4,8,16) for u,v in product(X,Y)):
            continue
        assert (x=="D" and y in "GA") or (y=="D" and x in "GA")
        viable.append((a,b))
    print("physical turns, ordered viable parallel tests",len(typ),len(viable))
    assert len(typ)==38 and len(viable)==80
    for p,s in DATA.items():
        for a,b,c in combinations(s[1],3):
            assert not all(typ[p,i+j][0] in "GAD" for i,j in combinations((a,b,c),2))
    return typ


def price_tests():
    tally=Counter()
    for k in (4,8,16):
        misses=[]
        for rows in combinations_with_replacement(sorted(MIN),k):
            mask=1
            for kind in rows:
                nxt=0
                for u in MIN[kind]:
                    nxt |= mask<<u
                mask=nxt
            if not ((mask >> (2*k)) & 1 or (mask >> (4*k)) & 1):
                other = 'C' if k%3==1 else 'D'
                assert Counter(rows)==Counter(G=k-1,**{other:1})
                misses.append(other)
            tally[k]+=1
        assert len(misses)==1
    for j in range(2,100):
        k=1<<j
        if k%3==1:
            assert (2*k-8)%3==0
            assert 3+9+2*(k-2)+3*((2*k-8)//3)==4*k
        else:
            u,r=divmod(2*k-10,3)
            assert r==0 and 0<=u<=k-2
            assert 5+9+2*(k-2)+3*u==4*k
            assert 12+2*(k-1)+3*u==4*k
    print("turn multisets", sorted(tally.items()), "exceptional counts", [1]*3)


def budget(typ):
    count = 0
    # P neighbor, possible single loss to a choosing cell, or other.
    for pat in product("PMO",repeat=5):
        a=sum(pat[i]=='M' and 'P' in (pat[i-1],pat[(i+1)%5]) for i in range(5))
        assert a<=3
        if a==3:
            i,j=[i for i,p in enumerate(pat)if p=='P']
            assert j-i in (2,3)
        count+=1
    for kind in ("X","R2","R6"):
        ports = DATA[kind][1]
        pairs = [p for k,p in typ if k==kind and typ[k,p][0] in 'AD']
        for i in range(3):
            for chosen in combinations(pairs,i):
                busy=set("".join(chosen))
                if len(busy)<2*i or kind=="R6" and i==2:
                    continue
                A=any(typ[kind,p][0]=="A" for p in chosen)
                if A:
                    assert all(typ[kind,p][0]=="A" for p in chosen)
                    if kind!="R6":
                        assert not any(typ[kind,u+v][0] in "CD" for u,v in combinations(ports,2)
                                       if u not in busy and v not in busy)
                    continue
                for s in (("34","56") if kind=="X" else ("2","4")):
                    assert all(len(set(p)&set(s))==1 for p in chosen)
                    assert i+len(set(s)-busy)<=len(ports)-3
                    assert all(typ[kind,a+b][0] not in 'CD' for a,b in combinations(ports,2)
                               if a not in s and b not in s)
                    count+=1
    print("marking and edge-budget patterns",count)


def hall_sample():
    rng=Random(523)
    n=0
    # Hall failures on randomly chosen triple rows. Enumerate a state
    # annihilating degree one and two. Parallel edges are allowed here,
    # as those already give the contradiction in the geometric test.
    for a in range(3,8):
        for _ in range(100):
            rows = [tuple(rng.sample(range(a),3)) for _ in range(a+1)]
            choices = [((),)+tuple(combinations(r,2)) for r in rows]
            for word in product(*choices):
                counts = Counter(k for pair in word for k in pair)
                if counts and min(counts.values())>=3:
                    break
            else:
                raise AssertionError(rows)
            n+=1
    print("overloaded incidence samples",n)


if __name__=="__main__":
    t=geometry()
    price_tests()
    budget(t)
    hall_sample()
