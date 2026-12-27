"""Checks for the centered-root and joint-residue reductions.
The examples check routing, not the asymptotic gate estimates.
"""
from itertools import product
from math import gcd
from random import Random


def all_paths(G,root):
    lengths=[set() for _ in G]
    def dfs(v,seen):
        lengths[v].add(len(seen)-1)
        for w in G[v]-seen:
            dfs(w,seen|{w})
    dfs(root,{root})
    return lengths


def samples():
    rng=Random(10774)
    count=[0,0,0]
    checked=0
    for H in range(3,8):
        for mode in range(3):
            for _ in range(24):
                G=[]
                def vertex():
                    G.append(set())
                    return len(G)-1
                def connect(x,y):
                    assert x!=y and x not in G[y]
                    G[x].add(y)
                    G[y].add(x)
                def chain(x,y,h):
                    vs=[x]+[vertex() for k in range(h-1)]+[y]
                    for a,b in zip(vs,vs[1:]):
                        connect(a,b)
                    return vs
                u,t=vertex(),vertex()
                if mode==0:
                    length=2*H+1
                    x,y=u,t
                    chain(u,t,length)
                    s2=2*length
                elif mode==1:
                    length=6*H+9
                    x,y=u,t
                    chain(u,t,3)
                    s2=length+3
                else:
                    x,y=vertex(),vertex()
                    for v in (x,y):
                        connect(u,v)
                        chain(v,t,2)
                    length=6*H+5
                    s2=length # coordinate relative to x along x--y
                units=[]
                widths=[]
                r=length
                nested=0
                while r:
                    if nested<3 and r>=3 and rng.randrange(4)==0:
                        k=rng.choice([q for q in (3,5,7) if q<=min(H,r)])
                        nested+=1
                        widths.append((k,2+rng.randrange(2)))
                    else:
                        widths.append((1,1))
                    r-=widths[-1][0]
                cuts=[0]
                a=x
                for k,m in widths:
                    b=vertex() if cuts[-1]+k<length else y
                    units.append([chain(a,b,k) for j in range(m)])
                    a=b
                    cuts.append(cuts[-1]+k)
                if mode==0:
                    hi=length
                    lo=max(c for c in cuts if c<hi-H)
                else:
                    lo=min(c for c in cuts if 2*c>=s2-6*H)
                    hi=max(c for c in cuts if 2*c<=s2)
                l=hi-lo
                assert H<l<=3*H
                L=lo+(mode==2)
                R=s2-hi+(mode==2)
                if mode==0:
                    R=length
                vertices={}
                old_to_kept={}
                through=1
                E=set()
                for j in range(cuts.index(lo),cuts.index(hi)):
                    through*=min(2,len(units[j]))
                    for arm in units[j][:2]:
                        for step,v in enumerate(arm):
                            p=cuts[j]+step-lo
                            assert vertices.setdefault(v,p)==p
                        for a,b in zip(arm,arm[1:]):
                            E.add((a,b))
                            old_to_kept[a]=old_to_kept.get(a,0)+1
                            old_to_kept[b]=old_to_kept.get(b,0)+1
                paths=all_paths(G,u)
                assert all(not 0<abs(h-k)<=6*H for h in paths[t] for k in paths[t])
                assert len(E)<=4**l
                for v,i in vertices.items():
                    if i in (0,l): continue
                    if old_to_kept[v]==2:
                        assert len(G[v])==2
                    assert {L+i,R+l-i}<=paths[v]
                    assert 0<R+l-L-2*i<=6*H
                    checked+=1
                count[mode]+=1
    print("equal parallel, unequal parallel, weighted peripheral",count)
    print("interior site root-price checks",checked)


def little_moduli():
    words=[]
    for n in range(1,9):
        for w in product("DW",repeat=n):
            if any(a==b=="W" for a,b in zip(w,w[1:])):continue
            if any(a==b=="D" for k in (2,6) for a,b in zip(w,w[k:])):continue
            words.append("".join(w))
    assert max(map(len,words))==4
    assert [w for w in words if len(w)==4]==["WDDW"]
    for n in (2,4):
        pairs=[]
        options=[w for w in words if len(w)==n]
        for a,b in product(options,repeat=2):
            if any(v==w=="D" and ({i+j,2*(n+1)-i-j}&{2,6})
                   for i,v in enumerate(a,1) for j,w in enumerate(b,1)):
                continue
            pairs.append((a,b))
        if n==2:
            assert sorted(pairs)==[("DW","WD"),("WD","DW")]
        else:
            assert not pairs
        print("pure parallel length",n+1,"word pairs",pairs)


def windows():
    # A blocker at distance one or two on each side. A blocker at distance
    # two requires the nearer site to be an ordinary bivalent.
    copies=0
    for r in range(4,65):
        for phase in range(r):
            for i,j in product((1,2),repeat=2):
                if (-i-phase)%r or (j-phase)%r:
                    continue
                assert (i,j,r,phase)==(2,2,4,2)
                for a,b in product("DWVR",repeat=2):
                    copies+=1
                    if "W" in (a,b):continue
                    if "V" in (a,b) or "R" in (a,b):continue
                    assert a==b=="D" # impossible at distance two
    assert copies==16
    print("blocked windows left before g=8 local test",copies)


def arithmetic():
    trials=0
    for f in range(1,9):
        menus=[{x for x in range(f) if m>>x&1} for m in range(1,1<<f)]
        def sums(A,B):
            return {(a+b)%f for a in A for b in B}
        for A,B in product(menus, repeat=2):
            g=gcd(f,*[a+b for R in (A,B) for a in R for b in R])
            round_set=sums({0}|sums(A,A),{0}|sums(B,B))
            U={0}
            for j in range(f-1):
                if len(U)==f//g:break
                U=sums(U,round_set)
            assert U==set(range(0,f,g))
            trials+=1
    print("two-role subgroup checks",trials)
    for g in [3,4,6,8]:
        orbit={pow(2,k,g) for k in range(8,32)}
        def good(A):
            return all(any((h+i+j)%g in orbit for i in A for j in A)
                       for h in {2*j%g for j in range(g)})
        if g in (3,4,6):assert good({0,1})
        if g==4:assert good({0,2})
        if g==8:
            assert not good({0,1})
            assert all(good({0,1,t,t+1}) for t in (2,4,6))
    print("extra-arm residue checks at 3,4,6,8 passed")


if __name__=="__main__":
    assert __debug__
    samples()
    little_moduli()
    windows()
    arithmetic()
