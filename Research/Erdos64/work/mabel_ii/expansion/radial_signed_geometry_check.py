"""Geometric controls for the puncture and signed-modulus arguments."""
from collections import Counter, deque
from itertools import combinations
from math import gcd
import random

import networkx as nx

rng=random.Random(827392)
C=Counter()


def split(vertices, pieces):
    """Partition the edge occurrences of a closed walk into simple cycles."""
    assert vertices[0]==vertices[-1] and len(vertices)==len(pieces)+1
    seq=[vertices[0]]
    keep=[]
    result=[]
    for v,e in zip(vertices[1:],pieces):
        keep.append(e)
        if v in seq:
            a=seq.index(v)
            result.append((seq[a:]+[v],keep[a:]))
            keep=keep[:a]
            seq=seq[:a+1]
        else:
            seq.append(v)
    assert len(seq)==1 and not keep
    return result


def transitions():
    for _ in range(620):
        count=rng.randrange(1,10)
        labels=[0]+[rng.randrange(count) for _ in range(rng.randrange(4,40))]+[0]
        near=[("p",i) for i in range(len(labels))]
        gaps=[]
        G=nx.Graph()
        for i,p in enumerate(near):
            nx.add_path(G,[p,("mid",i%3),("label",labels[i])])
            if i:
                gap=[near[i-1]]+[("g",i,j) for j in range(rng.randrange(8))]+[p]
                gaps.append(gap)
                nx.add_path(G,gap)
        total=split(labels,list(range(len(gaps))))
        seen=[]
        for label_cycle,indices in total:
            walk=[]
            names=[]
            for a,i in enumerate(indices):
                gap=gaps[i]
                assert label_cycle[a:a+2]==labels[i:i+2]
                nex=indices[(a+1)%len(indices)]
                if a==0:walk.extend(gap)
                else:walk.extend(gap[1:])
                names.extend([i]*(len(gap)-1))
                if i+1!=nex:
                    join=[("mid",(i+1)%3),("label",labels[nex]),("mid",nex%3),near[nex]]
                    walk.extend(join)
                    names.extend([None]*len(join))
            parts=split(walk,names)
            for cyc, ids in parts:
                assert len(set(cyc[:-1]))==len(cyc)-1
                assert all(G.has_edge(a,b) for a,b in zip(cyc,cyc[1:]))
                for i in set(ids)-{None}:
                    assert ids.count(i)==len(gaps[i])-1
                    if len(gaps[i])>=4:
                        assert len(cyc)>3 and nx.is_simple_path(G,cyc[:-1])
                        C["private gaps on simple cycles"]+=1
                    seen.append(i)
                if len(cyc)==3:C["separate backtracks"]+=1
                C["physical walk splits"]+=1
        assert sorted(seen)==list(range(len(gaps)))
        I=nx.Graph()
        I.add_nodes_from(range(len(total)))
        for h,j in combinations(range(len(total)),2):
            if set(total[h][0]) & set(total[j][0]):I.add_edge(h,j)
        assert nx.is_connected(I)
        for j in I:
            chain=nx.shortest_path(I,0,j)
            assert sum(len(total[h][1]) for h in chain)<=2*count
            C["shortest chains of label cycles"]+=1


def corrections():
    for B in range(1,12):
        g0=6; k=15
        for bits in range(1,1<<B):
            A=[x+1 for x in range(B) if bits>>x&1]
            g=gcd(*A)
            if g>g0:continue
            d0=rng.choice(A)
            b=d0//g
            queue=deque([0]); lists={0:[]}
            while queue:
                r=queue.popleft()
                for x in A:
                    h=(r+x//g)%b
                    if h not in lists:
                        lists[h]=lists[r]+[x]
                        queue.append(h)
            assert len(lists)==b
            union=[x for seq in lists.values() for x in seq]
            assert len(union)<=B*B
            union += [d0]*(B*B+k+g0)
            assert len(union)<=4*(B*B+k+g0+1)
            signed=[x*rng.choice([-1,1]) for x in union]
            baseline=sum(min(0,a) for a in signed)
            possible={0}
            for a in signed:
                possible |= {x+a for x in possible}
            normalized={x-baseline for x in possible}
            assert all(x in normalized for x in range(B*B,B*B+k+g0+1) if x%g==0)
            grid={x+y for x in normalized for y in range(g0+1)}
            low=((B*B+g-1)//g)*g
            assert all(x in grid for x in range(low,low+k+1))
            C["signed common-baseline corrections"]+=1


def layers():
    for g in range(5,25):
        h=g//gcd(g,2)
        def color(a):
            p=a%h
            return 2 if h%2 and p==h-1 else p%2
        for _ in range(44):
            n=rng.randrange(g+1,160)
            edges=[]
            for _ in range(380):
                i=rng.randrange(n-g)
                j=i+1+g*rng.randrange(1,1+(n-i-1)//g)
                edges.append((i,j))
            arr=[]
            for x in sorted(set(edges)):
                c,d=x
                assert (d-c-1)%g==0
                ok=True
                for a,b in arr:
                    if a<c<b<d:
                        if (2+b-c-(d-a))%g:
                            ok=False;break
                        assert (c-a-1)%h==0 and color(a)!=color(c)
                        C["interlacing residue pairs"]+=1
                if ok:arr.append(x)
            for z in range(3):
                layer=[(a,b) for a,b in arr if color(a)==z]
                assert not any(a<c<b<d for (a,b),(c,d) in combinations(layer,2))
                assert len(layer)*g<=2*n
                C["laminar chord-layer bounds"]+=1


if __name__=="__main__":
    transitions()
    corrections()
    layers()
    for key in sorted(C): print(key,C[key])
    print("All checks passed")
