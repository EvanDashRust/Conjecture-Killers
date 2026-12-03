"""Eliminate locally impossible consecutive column words, then inspect the
remaining arbitrary cyclic words. This is a finite graph on suffixes, with no
bound on the eventual prism order. Build only continuations of surviving words.
"""
from collections import Counter
import json
import sys
from strip import HERE, local

letters=[(r,a,b) for r in (1,3) for a,b in ((1,1),(1,3),(2,2),(3,1),(3,3))]


def follows(x,y):
    return (x[1]+x[2]+x[0]-y[0])%4==0


def components(words):
    """SCCs of the overlap digraph; only SCC-internal edges occur on a closed word."""
    g={}
    rev={}
    for w in words:
        u,v=w[:-1],w[1:]
        g.setdefault(u,[]).append(v)
        rev.setdefault(v,[]).append(u)
        g.setdefault(v,[])
        rev.setdefault(u,[])
    finish=[]
    seen=set()
    def dfs(u):
        if u in seen:return
        seen.add(u)
        for v in g[u]:dfs(v)
        finish.append(u)
    for u in g:dfs(u)
    component={}
    def reverse(u,i):
        if u in component:return
        component[u]=i
        for v in rev[u]:reverse(v,i)
    for i,u in enumerate(reversed(finish)):reverse(u,i)
    return [w for w in words if component[w[:-1]]==component[w[1:]]],component


def explore(max_width):
    previous={(l,) for l in letters}
    stats=[]
    rejected=[]
    for width in range(1,max_width+1):
        keep=[]
        cache={}
        for w in sorted(previous):
            for l in letters:
                v=w+(l,)
                if not follows(w[-1],l) or v[1:] not in previous:continue
                # The left outside rung does not affect the induced patch.
                key=(v[0][1:],v[1:])
                if key not in cache:cache[key]=local(v)['feasible']
                if cache[key]:keep.append(v)
                else:rejected.append(v)
        recurrent,ids=components(keep)
        previous=set(recurrent)
        kinds=Counter(ids[w[:-1]] for w in recurrent)
        stats.append(dict(width=width,tests=len(cache),local_allowed=len(keep),
                          recurrent=len(previous),component_edge_sizes=sorted(kinds.values(),reverse=True)))
        print(stats[-1],flush=True)
        (HERE/'strip_language.json').write_text(json.dumps(dict(stats=stats,recurrent=sorted(previous),
              minimal_rejected=rejected),separators=(',',':'))+'\n')
        if not previous:break


if __name__=='__main__':
    explore(int(sys.argv[1]))
