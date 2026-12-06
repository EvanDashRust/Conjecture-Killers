"""Repair only the nonprimitive geodesic menus by a true neighboring short ring."""

from collections import Counter
from mixed_short_ports import cycles, lengths
from short_turn_geodesics import audit, distances
from two_turn_geodesics import pair_seeds


def menu_primitive(signature):
    return any(d+1 in signature or d+2 in signature for d in signature)


def covered_neighbors(g,v):
    out=set()
    for c in cycles(g):
        if len(c)<=6 and v in c:
            i=c.index(v)
            out.update([c[i-1],c[(i+1)%len(c)]])
    return out


def repairs(g,q):
    current=covered_neighbors(g,q)
    if len(current)==3:
        yield g
        return
    assert len(current)==2
    n=len(g)
    seen=set()
    old_edges={(u,v) for u in range(n) for v in g[u] if u<v}
    def search(p,last,length):
        if len(p)==length:
            if p[-1] in current:
                return
            new=frozenset(tuple(sorted(e)) for e in zip(p,p[1:]+p[:1]))-old_edges
            if new in seen:
                return
            seen.add(new)
            h=[set(ns) for ns in g]+[set() for _ in range(last-n)]
            for u,v in new:
                h[u].add(v)
                h[v].add(u)
            if max(map(len,h))>3 or any(len(c) in (4,8,16) for c in cycles(h)):
                return
            yield h
            return
        u=p[-1]
        for v in range(last+1):
            if v in p:
                continue
            if u<n and len(g[u])==3 and v not in g[u]:
                continue
            if v<n and len(g[v])==3 and u not in g[v]:
                continue
            yield from search(p+[v],last+int(v==last),length)
    for a in current:
        for length in (3,5,6):
            yield from search([q,a],n,length)


def end_extensions(g,p,left):
    a=p[0] if left else p[-1]
    used=set(p)
    choices=list(g[a]-used)
    if len(g[a])<3:
        choices.extend(v for v,ns in enumerate(g) if v not in used and v not in g[a] and len(ns)<3)
        choices.append(len(g))
    for v in choices:
        h=[set(ns) for ns in g]
        if v==len(h):
            h.append(set())
        h[a].add(v)
        h[v].add(a)
        path=[v,*p] if left else [*p,v]
        if distances(h,path[0])[path[-1]]==len(path)-1 and len(h[v])<3:
            yield h,path


def check_neighborhood(g,p,sig,stats):
    stats['started']+=1
    for left in repairs(g,p[2]):
        for both in repairs(left,p[4]):
            for h,one in end_extensions(both,p,True):
                for final,path in end_extensions(h,one,False):
                    if any(len(c) in (4,8,16) for c in cycles(final)):
                        continue
                    ds=tuple(sorted(v-8 for v in lengths(final,path[0],path[-1])))
                    stats['completed']+=1
                    stats[ds]+=1
                    if not menu_primitive(ds):
                        raise AssertionError((ds,path,[(i,j) for i,a in enumerate(final) for j in a if i<j]))


def main():
    stats=Counter()
    for code in pair_seeds():
        audit(code,Counter(),{},0,lambda g,p,s:check_neighborhood(g,p,s,stats))
    print('initial cases with no baseline +1/+2',stats['started'],'completed records',stats['completed'])
    minima=sorted(k for k in stats if isinstance(k,tuple) and
                  not any(isinstance(j,tuple) and set(j)<set(k) for j in stats))
    print('minimal endpoint-increment spectra after both adjacent sites covered',minima)
    hard=[k for k in stats if isinstance(k,tuple) and 1 not in k and 2 not in k]
    print('records still lacking baseline +1/+2',sum(stats[k] for k in hard),
          'minimal hard menus',sorted(k for k in hard if not any(set(j)<set(k) for j in hard)))


if __name__=='__main__':
    main()
