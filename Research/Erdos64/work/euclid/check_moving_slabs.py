"""Actual shortest-side exits, repeated hits and numerical propagation checks."""
from collections import Counter
from random import Random
from itertools import combinations
import networkx as nx

rng=Random(649353)
cnt=Counter()


def side(g, start, goal, other, p):
    # Enumerate exits with no visit to either boundary until their end.
    stack = [[start]]
    while stack:
        path = stack.pop()
        for z in g[path[-1]]:
            if z in goal:
                yield path+[z]
            elif z not in path and z not in other and z not in p:
                stack.append(path+[z])


def verify(g, s, t, k):
    p=nx.shortest_path(g,s,t)
    d=len(p)-1
    h=nx.single_source_shortest_path_length(g,s)
    f={x:d-a for x,a in nx.single_source_shortest_path_length(g,t).items()}
    assert all(0<=h[x]-f[x]<=k for x in g)
    assert max(len(q)-1 for q in nx.all_simple_paths(g,s,t))<=d+k
    for i in range(d):
        for j in range(i+2,d+1):
            left={x for x in g if h[x]<=i}
            right={x for x in g if f[x]>=j}
            pool=set(range(i+1,j))
            R=[(x,b) for x in sorted(pool) for b in side(g,p[x],right,left,p)]
            assert all(len(b)-1<=j-x+k for x,b in R)
            for x,b in R:
                assert min(f[z] for z in b)>=x-k
                for u,v in combinations(range(len(b)),2):
                    assert v-u <= f[b[v]]-f[b[u]]+k
                cnt['right']+=1
            for J in range(j,d+1):
                upper={x for x in g if f[x]>=J}
                A=[(y,b) for y in sorted(pool) for b in side(g,p[y],left,upper,p)]
                for x,b in R:
                    work=[]
                    for y,c in A:
                        if not x+k+1<=y<=j-k-1:
                            continue
                        assert not set(c) & right
                        assert set(c) & set(b)
                        pos=next(z for z,v in enumerate(b) if v in c)
                        assert 1<=pos<=k
                        q=c[c.index(b[pos]):][::-1]+b[:pos][::-1]+p[x+1:j+1]
                        assert nx.is_simple_path(g,q)
                        assert q[0] in left and q[-1] in right and len(q)-1<=j-i+k
                        cnt['first_hit']+=1
                        work.append((y,c))
                        cnt['obstructed']+=1
                    for (a,first),(z,last) in combinations(work,2):
                        if set(first)&set(last):
                            continue
                        names=[(u,0 if v in first else 1) for u,v in enumerate(b)
                               if v in first or v in last]
                        for (u,I),(v,J0) in zip(names,names[1:]):
                            if I==J0:
                                continue
                            assert v-u <= k
                            c1,c2=(first,last) if I==0 else (last,first)
                            pos=a if I==0 else z
                            q=c2[c2.index(b[v]):][::-1]+b[u:v][::-1]+c1[:c1.index(b[u])][::-1]+p[pos+1:j+1]
                            assert nx.is_simple_path(g,q)
                            assert q[0] in left and q[-1] in right and len(q)-1<=j-i+k
                            cnt['reversals']+=1
            cnt['bands']+=1


for _ in range(50):
    m=rng.randint(4,12)
    g=nx.path_graph(m+1)
    for pos in rng.sample(range(m), rng.randrange(4)):
        g.add_edges_from([(pos,m+1+pos),(m+1+pos,pos+1)])
    for j in range(rng.randrange(2)):
        x,y=sorted(rng.sample(range(m+1),2))
        nx.add_path(g,[x]+list(range(100+j*m,100+j*m+y-x-1))+[y])
    costs=[len(p)-1 for p in nx.all_simple_paths(g,0,m)]
    verify(g,0,m,max(costs)-min(costs))

# A real overlap across a long distance. A and B share the middle part of a
# second rail. Every s,t path has length at most 24. The shortest length is 20.
g=nx.path_graph(21)
nx.add_path(g,[0]+list(range(21,40))+[20])
g.add_edges_from([(4,25),(14,33)])
verify(g,0,20,4)
assert cnt['obstructed']>0 and cnt['first_hit']>0

# Also check the ordering argument for a list with repetitions.
for k in range(8):
    for _ in range(500):
        word=[rng.randrange(k+3) for i in range(14)]
        last=max(set(word),key=word.index)
        pos=word.index(last)
        if all(pos-max(i for i in range(pos) if word[i]==x)<=k
               for x in set(word)-{last}):
            assert len(set(word))<=k+1
        cnt["lists"]+=1

for k in list(range(81))+[10**8,10**50]:
    for z in [0,2,13,10**50]:
        for q in (0,1,99999):
            L=10**12*((k+1)**2+z)+q
            b=L//10**5
            assert b>=k+1 and (L+b-1)//b+1<=2*10**5
            assert 2000*(3*b+k+2+2*10**5*(k+1))<L
            assert 200*(128*(k+1)**2+5*z+10)<L
            assert L//2000 > 3*b+2
            assert L//20 > L//50+2
            assert L//100 > k+1
            cnt["margins"]+=1
print(dict(sorted(cnt.items())))
