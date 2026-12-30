"""Small controls for cross_power_receivers.md. Uses only the standard library."""
from itertools import combinations, product
from random import Random

def conn(edges,s,t,banned,dropped):
    V={s}
    while True:
        old=len(V)
        for i,(a,b) in enumerate(edges):
            if i in dropped or a in banned or b in banned:continue
            if a in V or b in V:V.update((a,b))
        if old==len(V):return t in V

def bridges():
    # For every graph on four vertices, exhaustive sampling with one extra
    # vertex and one extra edge permitted as faults.
    U=range(4)
    pairs=list(combinations(U,2))
    tested=sampled=0
    for counts in product(range(3), repeat=6):
        if sum(counts)>6:continue
        edges=[p for p,c in zip(pairs,counts) for _ in range(c)]
        es=range(len(edges))
        bad=set()
        for i,(s,t) in enumerate(edges):
            for v in set(U)-{s,t}:
                for f in es:
                    if not conn(edges,s,t,{v},{i,f}):
                        bad.add(i)
        if not bad:continue
        hits=[0]*len(edges)
        for mask in range(1<<(4+len(edges))):
            banned={v for v in U if (mask>>v)&1}
            dropped={i for i in es if (mask>>(i+4))&1}
            live=0
            for i,(s,t) in enumerate(edges):
                if i not in dropped and s not in banned and t not in banned:
                    if not conn(edges,s,t,banned,dropped|{i}):
                        hits[i]+=1
                        live+=1
            assert live<=max(0,3-len(banned))
            sampled+=1
        for i in bad:
            assert 32*hits[i]>=1<<(4+len(edges))
        tested+=1
    print("multigraph and joint samples",tested,sampled)

def rethread():
    # 16,25,38,47 and rotation by a full two-tip bin.
    for shift in (0,2,4,6):
        turn=lambda i:(i+shift-1)%8+1
        pairs=[(turn(a),turn(b)) for a,b in ((1,6),(2,5),(3,8),(4,7))]
        links=pairs+[(2,3),(4,5),(6,7),(8,1)]
        assert all(conn(links,1,x,set(),set()) for x in range(1,9))
        assert all(sum(x in p for p in links)==2 for x in range(1,9))
    print("one-cycle cyclic bin orders",4)

def paths():
    # In an arbitrary connected private region between two tips, any
    # return is at most twice the larger of their prices to the label.
    rng=Random(1964)
    for _ in range(1200):
        size=rng.randrange(2,7)
        x,y,z=size,size+1,size+2
        adj=[set() for i in range(size+3)]
        for i in range(1,size+3):
            adj[i].add(rng.randrange(min(size,i)))
        for i in range(1,size+3):
            for j in range(min(size,i)):
                if rng.randrange(4)==0:adj[i].add(j)
            for j in tuple(adj[i]):adj[j].add(i)
        def longest(s,t,exclude):
            def rec(v,S):
                if v==t:return len(S)-1
                return max((rec(w,S|{w}) for w in adj[v]-S-exclude),default=-1)
            return rec(s,{s})
        m=max(longest(x,z,{y}),longest(y,z,{x}))
        assert longest(x,y,{z})<=2*m
        assert max(longest(x,z,set()),longest(y,z,set()))<=3*m
    print("private regions",1200)

if __name__=="__main__":
    assert __debug__
    bridges()
    rethread()
    paths()
