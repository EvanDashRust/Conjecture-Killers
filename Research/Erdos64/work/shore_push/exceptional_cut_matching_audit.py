"""Independent marked-link exact-cover search, followed by literal physical DFS."""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
import sys


class Side:
    def __init__(self, line):
        d,self.n,m,*data=map(int,line.split())
        self.p=data[:d]
        self.edges=list(zip(data[d::2],data[d+1::2]))
        assert len(self.edges)==m
        adj=[[] for _ in range(self.n)]
        for u,v in self.edges:
            adj[u].append(v);adj[v].append(u)
        def dfs(u,v,seen):
            if u==v:
                return 1<<(len(seen)-1)
            z=0
            if len(seen)<=14:
                for w in adj[u]:
                    if w not in seen:
                        z |= dfs(w,v,seen|{w})
            return z
        pairs={(u,v):dfs(u,v,{u}) for u,v in combinations_with_replacement(set(self.p),2)}
        self.lengths=[[pairs[u,v] if (u,v) in pairs else pairs[v,u] for v in self.p] for u in self.p]


@lru_cache(None)
def compatible(x,y,ignore_dyadics):
    for a in range(15):
        if x&(1<<a):
            for b in range(15):
                if y&(1<<b) and (a+b<=1 or (not ignore_dyadics and a+b in (2,6,14))):
                    return False
    return True


def physical_witness(a,b,joins,mark):
    adj=[set() for _ in range(a.n+b.n)]
    full=a.edges+[(a.n+u,a.n+v) for u,v in b.edges]+[
        (a.p[i],a.n+b.p[j]) for i,j in joins if (i,j)!=mark]
    for u,v in full:
        assert u!=v and u not in adj[v]
        adj[u].add(v);adj[v].add(u)
    def dfs(start,path):
        if len(path) in (4,8,16) and start in adj[path[-1]]:
            return tuple(path)
        if len(path)<16:
            for w in adj[path[-1]]:
                if w>start and w not in path:
                    result=dfs(start,path+[w])
                    if result:
                        return result
    for v in range(len(adj)):
        result=dfs(v,[v])
        if result:
            return result


def check(a,b):
    d=len(a.p)
    full=(1<<d)-1
    ids=range(d)
    matrices=[]
    for loose in (False,True):
        matrices.append([[[sum(1<<l for l in ids if l!=j and compatible(a.lengths[i][k],b.lengths[j][l],loose))
                           for k in ids] for j in ids] for i in ids])
    tight,loose=matrices
    survivors=set()
    for i0 in ids:
        if a.p[i0] in a.p[:i0]:continue
        for j0 in ids:
            if b.p[j0] in b.p[:j0]:continue
            remaining=[(i,loose[i0][j0][i]&full) for i in ids if i!=i0]
            def extend(open_rows,assignment):
                if not open_rows:
                    physical=tuple(sorted((a.p[i],b.p[j]) for i,j in assignment))
                    key=(physical,(a.p[i0],b.p[j0]))
                    if key not in survivors:
                        survivors.add(key)
                        result=physical_witness(a,b,assignment,(i0,j0))
                        assert result, (a.edges,b.edges,key)
                    return
                counts=[v.bit_count() for _,v in open_rows]
                k=counts.index(min(counts)); i,options=open_rows[k]
                if not options:return
                rest=open_rows[:k]+open_rows[k+1:]
                last=set()
                while options:
                    bit=options&-options;options^=bit;j=bit.bit_length()-1
                    if b.p[j] in last:continue
                    last.add(b.p[j])
                    reduced=[(h,w&tight[i][j][h]) for h,w in rest]
                    if all(w for _,w in reduced):
                        extend(reduced,assignment+[(i,j)])
            extend(remaining,[(i0,j0)])
    return len(survivors)


def main(path):
    with open(path,encoding='ascii') as f:
        sides=[Side(line) for line in f]
    for d in range(6,11):
        group=[s for s in sides if len(s.p)==d]
        result=Counter(check(a,b) for a,b in combinations_with_replacement(group,2))
        print('d',d,'marked two-link survivors',sum(k*m for k,m in result.items()),
              'by side-pair count',sorted(result.items()),'after physical DFS 0',flush=True)


if __name__=='__main__':
    main(sys.argv[1])
