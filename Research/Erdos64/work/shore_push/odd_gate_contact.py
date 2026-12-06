"""Test actual two-seam contacts across the unique exceptional tip discrepancy."""
import json
from collections import Counter
from itertools import product
from odd_gate_hex_ring import physical,menu


def witness(g):
    powers={1<<j for j in range(2,len(g).bit_length()) if 1<<j<=len(g)}
    for s in range(len(g)):
        p=[s]
        def dfs(u,used):
            if len(p) in powers and s in g[u] and p[1]<u:
                return tuple(p)
            if len(p)==max(powers):return None
            for v in sorted(g[u]):
                if v>s and not used>>v&1:
                    p.append(v)
                    w=dfs(v,used|1<<v)
                    if w:return w
                    p.pop()
        w=dfs(s,1<<s)
        if w:return w
    return None


def run(t):
    counts=Counter();bad=[]
    for z in range(1,t):
        c=tuple(int(i!=z) for i in range(t+1))
        for i in range(max(0,z-2),z):
            for j in range(z,min(t,i+3)):
                for a,b in product(range(2),repeat=2):
                    seams=[]
                    g=physical(c,4,7,None,seams)
                    u,v=seams[i][a],seams[j][b]
                    if v in g[u]:continue
                    g[u].add(v);g[v].add(u)
                    r,s=seams[i][1-a],seams[j][1-b]
                    k=len(g);g.extend([{r,k+1},{k,s}])
                    g[r].add(k);g[s].add(k+1)
                    actual=witness(g)
                    if actual is None:
                        bad.append([z,i,j,a,b])
                    else:
                        assert len(set(actual))==len(actual) and all(v in g[u] for u,v in zip(actual,actual[1:]+actual[:1]))
                        counts[len(actual)]+=1
    return dict(t=t,witness_lengths=counts,avoiding=bad)


def small_exceptions():
    counts=Counter();bad=[]
    for t in range(2,10):
        for c in product((0,1),repeat=t+1):
            for q in (5,7):
                for span in range(1,q-2):
                    if (t+span+sum(c))%2:continue
                    if any(menu(c,span,None)>>p&1 for p in (4,8,16,32,64)):continue
                    for i in range(t-1):
                        for j in range(i+1,min(t,i+3)):
                            for a,b in product(range(2),repeat=2):
                                seams=[]
                                g=physical(c,span,q,None,seams)
                                u,v=seams[i][a],seams[j][b]
                                if v in g[u]:continue
                                g[u].add(v);g[v].add(u)
                                r,s=seams[i][1-a],seams[j][1-b]
                                k=len(g);g.extend([{r,k+1},{k,s}]);g[r].add(k);g[s].add(k+1)
                                cycle=witness(g)
                                if cycle:counts[len(cycle)]+=1
                                else:bad.append([t,c,q,span,i,j,a,b])
    return dict(lengths=counts,missing=bad)


if __name__=='__main__':
    print(json.dumps(dict(straddling=[run(3),run(7)],small=small_exceptions()),separators=(',',':')))
