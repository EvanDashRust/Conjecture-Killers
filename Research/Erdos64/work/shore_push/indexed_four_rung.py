"""Exact four-rung search on two open rails. Input pi maps top positions to bottom."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from itertools import combinations, permutations
from pathlib import Path
import argparse
import json

from physical_four_arm_probe import stored_matching, segment

HERE = Path(__file__).resolve().parent

class DiamondIndex:
    def __init__(self, pi):
        assert sorted(pi) == list(range(len(pi)))
        self.pi = pi
        self.inverse = [0] * len(pi)
        self.lines = {1:defaultdict(list), -1:defaultdict(list)}
        for x,y in enumerate(pi):
            self.inverse[y] = x
            for sign in (-1,1):
                self.lines[sign][x + sign*y].append(x)

    def boundary(self, x, y, radius, floor, ymin, ymax):
        """Enumerate |z-x|+|pi[z]-y|=radius, z>floor, ymin<=pi[z]<=ymax.
        Both differences are required nonzero, so quadrants are disjoint."""
        for sx in (-1,1):
            for sy in (-1,1):
                lo, hi = max(1,ymin-y), min(radius-1,ymax-y)
                if sy == -1:
                    lo, hi = max(1,y-ymax), min(radius-1,y-ymin)
                if lo>hi:
                    continue
                ends = (x+sx*(radius-hi), x+sx*(radius-lo))
                left, right = max(floor+1,min(ends)),max(ends)
                if left>right:
                    continue
                row=self.lines[sx*sy].get(x+sx*sy*y+sx*radius, ())
                for i in range(bisect_left(row,left),bisect_right(row,right)):
                    yield row[i]

    def cycles(self, target):
        n=len(self.pi)
        budget=target-4
        for a in range(1,min(n,budget-2)):
            for x in range(n-a):
                b=x+a
                u,v=self.pi[x],self.pi[b]
                # The first bottom gap reaches y from u, without visiting v.
                for step in (-1,1):
                    limit=min(budget-a-2, u if step<0 else n-1-u)
                    if (v-u)*step>0:
                        limit=min(limit,abs(v-u)-1)
                    for gap in range(1,limit+1):
                        y=u+step*gap
                        c=self.inverse[y]
                        if c<=b:
                            continue
                        # Second bottom interval must stay strictly on v's side.
                        ymin,ymax=(max(u,y)+1,n-1) if v>max(u,y) else (0,min(u,y)-1)
                        for z in self.boundary(c,v,budget-a-gap,b,ymin,ymax):
                            yield x,b,z,c

def physical(pi, quad):
    x,b,z,c=quad
    n=len(pi)
    return (segment(x,b)+[n+i for i in segment(pi[b],pi[z])]
            +segment(z,c)+[n+i for i in segment(pi[c],pi[x])])

def literal(pi):
    """Independent ordinary-graph DFS, accept cycles with exactly four matching edges."""
    n=len(pi)
    adj=[set() for _ in range(2*n)]
    for x,y in enumerate(pi):
        adj[x].add(n+y); adj[n+y].add(x)
    for off in (0,n):
        for i in range(off,off+n-1):
            adj[i].add(i+1); adj[i+1].add(i)
    out=set()
    def visit(path, used, rungs):
        for v in adj[path[-1]]:
            cross=(path[-1]<n)!=(v<n)
            rr=rungs+([min(v,path[-1])] if cross else [])
            if len(rr)>4: continue
            if v==path[0] and len(path)>2 and len(rr)==4:
                out.add((len(path),tuple(sorted(rr))))
            elif v>path[0] and v not in used:
                visit(path+[v],used|{v},rr)
    for v in range(n):
        visit([v],{v},[])
    return out

def check_small():
    count=hits=0
    for n in range(2,7):
        for pi in permutations(range(n)):
            idx=DiamondIndex(pi)
            got=set()
            for d in range(8,2*n+1):
                for q in idx.cycles(d):
                    key=(d,tuple(sorted(q)))
                    assert key not in got
                    p=physical(pi,q)
                    assert len(set(p))==len(p)==d
                    got.add(key)
            assert got==literal(pi)
            count+=1; hits+=len(got)
    print('direct DFS agrees on',count,'permutations and',hits,'four-rung cycles')

def host(name,d):
    n=json.loads((HERE/(name+'.json')).read_bytes())['rail_sites']
    pi=stored_matching(name,n)
    assert pi[0]!=0 and pi[-1]!=n-1
    idx=DiamondIndex(pi)
    quad=next(idx.cycles(d))
    walk=physical(pi,quad)
    assert len(set(walk))==len(walk)==d
    # Also require that the indexed boundary query identifies the stored witness.
    saved=json.loads((HERE/(name+'_four_'+str(d)+'.json')).read_bytes())['cycle']
    q=sorted(min(a,b) for a,b in zip(saved,saved[1:]+saved[:1]) if (a<n)!=(b<n))
    x,b,z,c=q
    for z,c in ((z,c),(c,z)):
        u,y,v=pi[x],pi[c],pi[b]
        if min(u,y)<=v<=max(u,y): continue
        lo,hi=(max(u,y)+1,n-1) if v>max(u,y) else (0,min(u,y)-1)
        radius=d-4-(b-x)-abs(y-u)
        if z in idx.boundary(c,v,radius,b,lo,hi):
            w=physical(pi,(x,b,z,c))
            i=saved.index(w[0])
            rotated=saved[i:]+saved[:i]
            if w==rotated or w==[rotated[0]]+rotated[:0:-1]: break
    else: raise AssertionError('saved physical cycle missing')
    print(name,d,'first indexed rungs',quad,'stored cycle recovered',q)
    return {'host':name,'target':d,'rungs':quad,'cycle':walk}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['small','hosts'])
    args=parser.parse_args()
    if args.mode=='small': check_small()
    else:
        data=[host('lifted_shore_170',32),host('reflected_shore_16',1024)]
        (HERE/'indexed_four_rung_witnesses.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
