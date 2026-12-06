"""Finite physical templates when a second seam of the added hexagon crosses the exceptional gap."""
from itertools import product
from collections import Counter
import json
from odd_gate_hex_ring import physical


def template(left,right,ell,zoff,a,b,limit):
    t=left+right+ell+1
    z=left+1+zoff
    c=tuple(int(i!=z) for i in range(t+1))
    seams=[]
    g=physical(c,4,7,None,seams)
    i,j=left,left+ell
    u,v=seams[i][a],seams[j][b]
    if v in g[u]:return 'duplicate'
    g[u].add(v);g[v].add(u)
    r,s=seams[i][1-a],seams[j][1-b]
    k=len(g);g.extend([{r,k+1},{k,s}]);g[r].add(k);g[s].add(k+1)
    pumps=[]
    if left==limit:pumps.append(0)
    if right==limit:pumps.append(t-1)
    def test(p):
        n=len(p)
        edges={tuple(sorted(e)) for e in zip(p,p[1:]+p[:1])}
        types=[]
        for h in pumps:
            idx=h+1
            short=tuple(sorted([2*idx,2*((idx+1)%(t+1))+(c[idx])]))
            long=tuple(sorted(seams[h]))
            types.append((short in edges,long in edges))
        if not any(x or y for x,y in types) and n>=4 and not n&(n-1):return 'local'
        if n==2*(t+1) and all(x and not y for x,y in types):return 'short'
        if n==4*(t+1) and all(y and not x for x,y in types):return 'long'
    for start in range(len(g)):
        path=[start]
        def walk(u,seen):
            if len(path)>=3 and start in g[u] and path[1]<u:
                out=test(path)
                if out:return out
            for v in g[u]:
                if v>start and not seen>>v&1:
                    path.append(v)
                    out=walk(v,seen|1<<v)
                    if out:return out
                    path.pop()
        found=walk(start,1<<start)
        if found:return found
    return 'missing'


def run(limit):
    cnt=Counter();bad=[]
    for l,r in product(range(limit+1),repeat=2):
        for ell in (1,2):
            for z,a,b in product(range(ell),range(2),range(2)):
                result=template(l,r,ell,z,a,b,limit)
                cnt[result]+=1
                if result=='missing':bad.append([l,r,ell,z,a,b])
    return dict(limit=limit,counts=cnt,missing=bad)


if __name__=='__main__':
    import sys
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 2),separators=(',',':')))
