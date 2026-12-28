"""Independent checks for prescribed_turn, row_gain, and the marker-cut proof.

Small graph controls use the generator of check_positive_cross.py.
The count argument is also tested without assigning a graph to every table.
"""
from itertools import product, combinations, permutations
from collections import Counter
from random import Random
from check_positive_cross import samples, binary, paths


def check_rows():
    c=Counter()
    for n in range(4,10):
        for graph in samples(n):
            if not binary(graph):
                continue
            c["graphs"]+=1
            low=set(i for i in graph if len(graph[i])==2)
            sizes={}
            for a,b in combinations(graph,2):
                p=paths(graph,a,b)
                sizes[a,b]=sizes[b,a]=(min(p),max(p))
            for sites in combinations(graph,4):
                if not low<=set(sites):
                    continue
                for x,w,y,z in permutations(sites):
                    pairs=((x,y),(x,z),(w,y),(w,z))
                    dist=[sizes[key][0] for key in pairs]
                    gains=[sizes[key][1]-2*sizes[key][0] for key in pairs]
                    c["rows"]+=1
                    c["full starts"]+=int(len(graph[x])>=3)
                    assert max(gains[0:2])>=0
                    assert sum(gains[0:2])>=-1
                    assert max(gains)>=1
                    if gains[0]<0:
                        c["negative"]+=1
                        if gains[1]==0:
                            c["zero mate"]+=1
                            if len(graph[x])==2:
                                assert z in graph[y]
                        if gains[0]==-2:
                            assert gains[1]>=1 and gains[2]>=1
                    if gains==[-1,0,0,1]:
                        assert x in graph[w] and z in graph[y]
    return sorted(c.items())


def check_joined():
    # Contacts in each triple are listed as (first, second, joining).
    triangle=[(0,1),(1,2),(2,0)]
    mask=[(5,0),(0,6),(6,4),(4,3),(3,5),(5,1),(1,3),(6,2),(2,4)]
    types=[]
    for edges,ports in ((triangle,(0,1,2)),(mask,(0,1,2))):
        for p in permutations(ports):
            types.append((edges,p))
    cases=tight=0
    for (l,a),(r,b),bridge in product(types,types,(False,True)):
        # Use explicit edge sets at a shared site or a connecting edge.
        names={i:10+i for i in range(7)}
        if not bridge:
            names[b[2]]=a[2]
        edges=l+[(names[x],names[y]) for x,y in r]
        if bridge:
            edges=edges+[(a[2],names[b[2]])]
        g={i:set() for e in edges for i in e}
        for x,y in edges:
            g[x].add(y)
            g[y].add(x)
        left=(a[0],names[b[0]])
        right=(a[1],names[b[1]])
        for lft,rgt in product(permutations(left),permutations(right)):
            pp=[paths(g,i,j) for i,j in product(lft,rgt)]
            gain=tuple(max(z)-2*min(z) for z in pp)
            d=tuple(min(z) for z in pp)
            assert gain[0]+gain[1]>=-1 and max(gain[:2])>=0
            if gain[:3]==(-1,0,0) and gain[3]<=1:
                assert d==(3,1,1,3)
                tight+=1
            cases+=1
    return cases,tight


def gscore(bits,tabs):
    return len(bits)-2*sum(bits)+sum(
        g[2*bits[i]+bits[i+1]] for i,g in enumerate(tabs))


def check_tables():
    tabs=[g for g in product(range(-2,3),repeat=4)
          if min(g[0]+g[1],g[2]+g[3],g[0]+g[2],g[1]+g[3])>=-1]
    c=Counter()
    for g in tabs:
        x=g[0]+1
        r=x+g[1]
        s=x+g[2]
        assert min(r,s)>=0
        if x==3:
            assert r+s>=2
        if r+s==0:
            gain=g[0]+g[3]-g[1]-g[2]
            assert gain==3*x-1+g[3] and g[3]>=x-1
            if x>=1 or (x==0 and g[3]==2):
                assert gain>=1
        c['tables']+=1

    rng=Random(643901)
    neutral=[g for g in tabs if g[:3]==(-1,0,0) and g[3]<=1]
    for k in range(4,11):
        assignments=[z for z in product(range(2),repeat=k) if sum(z)<=(k+1)//2]
        for _ in range(150):
            t=[rng.choice(neutral if rng.randrange(3) else tabs) for j in range(k-1)]
            x=[a[0]+1 for a in t]
            r=[a[1]+j for j,a in zip(x,t)]
            s=[a[2]+j for j,a in zip(x,t)]
            values={bits:gscore(bits,t) for bits in assignments}
            high=max(values.values())
            c['assignments']+=len(values)
            alt=tuple(i%2 for i in range(k))
            A=values[(0,)*k]
            assert A==1+sum(x)
            assert 2*A+values[alt]+values[tuple(1-y for y in alt)]==2+sum(r)+sum(s)
            changes=[values[tuple(int(i==j) for i in range(k))]-A for j in range(k)]
            for i in range(1,k-1):
                assert changes[i]==-2*(x[i-1]+x[i])+r[i-1]+s[i]
            for j,a in enumerate(t):
                zz=tuple(int(i in (j,j+1)) for i in range(k))
                assert values[zz]-A==changes[j]+changes[j+1]+a[0]+a[3]-a[1]-a[2]
            assert high>=1
            c['chains']+=1

    # Long schematic examples with deliberately uneven crossing lengths.
    # In the neutral family the score alone stays at one.
    for T in (3,5,20,41):
        k=224*T
        t=[(-1,0,0,1)]*(k-1)
        centers=[rng.choice((4,5,7,100000,2**80)) for j in range(k)]
        keep=centers.index(max(centers))
        chosen=[i for i in range(1,k-1,2) if i!=keep][:T]
        d=[rng.choice((3,8,10,83)) for i in range(k-1)]
        turns=[(x,x+rng.randint(-2,1),x+rng.randint(-2,1),x) for x in d]
        runs=[]
        for j in range(T+1):
            bits=[int(i in chosen[:j]) for i in range(k)]
            score=gscore(bits,t)
            assert score==1
            lo=sum((1 if a else v) for a,v in zip(bits,centers))
            lo+=sum(g[2*bits[i]+bits[i+1]] for i,g in enumerate(turns))
            if runs:
                assert lo<runs[-1][0]<=2*lo+score+1
            runs.append((lo,2*lo+score))
        assert runs[0][1]-2*runs[-1][0]>=T
        c['long flips']+=T
    return sorted(c.items())


if __name__=='__main__':
    print('physical rows',check_rows())
    print('joined graphs, tight mixed orientations',check_joined())
    print('schematic controls',check_tables())
