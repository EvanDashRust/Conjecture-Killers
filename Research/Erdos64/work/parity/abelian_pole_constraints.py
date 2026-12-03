"""Branch on the self-intersections needed to avoid balanced dyadic lifts.

Relations span a subspace in the vector space of cotree edge counts over F_p.
A walk closes whenever its total is a relation. Such a walk is a simple
cycle unless an interval between two equal projected vertices is a relation.
Thus each closed balanced walk supplies a necessary disjunctive condition.
"""
from collections import Counter,defaultdict,deque
from functools import lru_cache
from pathlib import Path
import argparse,json
from pole_covers import LIB,wiring,graph6,bits


def projected(g,chords,L,representatives=None):
    rank=len(chords); w=[0]*rank
    label={e:(i,1) for i,e in enumerate(chords)}
    label.update({(v,u):(i,-1) for i,(u,v) in enumerate(chords)})
    adj=[list(bits(row)) for row in g]; forms=set()
    def walk(path,prefs):
        v=path[-1]
        for a in adj[v]:
            if a<path[0] or (len(path)>1 and a==path[-2]):continue
            final=len(path)==L
            if final and (a!=path[0] or v<=path[1]):continue
            edge=label.get((v,a))
            if edge:w[edge[0]]+=edge[1]
            if final:
                # The same projected vertex may occur at two nonfinal positions.
                by=defaultdict(list); gaps=set()
                for b,t in zip(path,prefs):
                    for s in by[b]:gaps.add(tuple(x-y for x,y in zip(t,s)))
                    by[b].append(t)
                if (0,)*rank not in gaps:
                    key=(tuple(w),tuple(sorted(gaps)));forms.add(key)
                    if representatives is not None:representatives.setdefault(key,tuple(path))
            else:walk(path+[a],prefs+[tuple(w)])
            if edge:w[edge[0]]-=edge[1]
    for u in range(len(g)):walk([u],[tuple(w)])
    return forms


def witness(g,chords,p,R,L):
    """A simple cycle of length L is in the closed L/2-ball of its root."""
    r=len(chords);pivots={i for i,b in R};free=[i for i in range(r) if i not in pivots]
    if len(g)*p**len(free)<L:return
    lab={};zero=(0,)*len(free)
    for k,(a,b) in enumerate(chords):
        e=[int(i==k) for i in range(r)]
        for j,row in R:
            if e[j]:e=[(x-e[j]*y)%p for x,y in zip(e,row)]
        v=tuple(e[i] for i in free);lab[a,b]=v;lab[b,a]=tuple((-x)%p for x in v)
    return ball_cycle(g,lab,zero,L,lambda x,y:tuple((a+b)%p for a,b in zip(x,y)))


def ball_cycle(g,lab,zero,L,plus):
    adj=[[(a,lab.get((b,a),zero)) for a in bits(row)] for b,row in enumerate(g)]
    # Translation in a fiber lets one test one root per base vertex.
    for root in sorted(range(len(g)),key=lambda v:(-len(adj[v]),v)):
        verts=[(root,zero)];idx={verts[0]:0};dist=[0];arcs=[[]]
        for i,(v,word) in enumerate(verts):
            for a,delta in adj[v]:
                target=(a,plus(word,delta))
                j=idx.get(target)
                if j is None:
                    if dist[i]==L//2:continue
                    j=len(verts);idx[target]=j;verts.append(target)
                    dist.append(dist[i]+1);arcs.append([])
                arcs[i].append(j)
        if len(verts)<L:continue
        used=bytearray(len(verts));used[0]=1;path=[0]
        def dfs(v,left):
            if left==1:
                if 0 in arcs[v]:return [verts[idx][0] for idx in path]
                return
            for w in arcs[v]:
                if used[w] or dist[w]>=left:continue
                used[w]=1;path.append(w);z=dfs(w,left-1)
                if z:return z
                path.pop();used[w]=0
        cycle=dfs(0,L)
        if cycle:return cycle


def walk_forms(path,chords):
    lab={e:(i,1) for i,e in enumerate(chords)}
    lab.update({(v,u):(i,-1) for i,(u,v) in enumerate(chords)})
    by=defaultdict(list);w=[0]*len(chords);gaps=set()
    for v,a in zip(path,path[1:]+path[:1]):
        for s in by[v]:gaps.add(tuple(x-y for x,y in zip(w,s)))
        by[v].append(tuple(w));edge=lab.get((v,a))
        if edge:w[edge[0]]+=edge[1]
    return tuple(w),gaps


def search(name,p,lengths,lazy=()):
    g=graph6(LIB[name]);tree,chords=wiring(g);rank=len(chords);zero=(0,)*rank
    @lru_cache(None)
    def line(v):
        r=tuple(x%p for x in v)
        a=next((x for x in r if x),0)
        return tuple(x*pow(a,-1,p)%p for x in r) if a else zero
    constraints=set()
    for L in lengths:
        for t,gaps in projected(g,chords,L):
            t=line(t);gaps=frozenset(map(line,gaps))
            if zero not in gaps and t not in gaps:constraints.add((t,tuple(sorted(gaps))))
    cons=sorted(constraints,key=lambda x:(len(x[1]),x))
    @lru_cache(None)
    def residual(R,v):
        for j,b in R:
            if v[j]:v=tuple((x-v[j]*y)%p for x,y in zip(v,b))
        return line(v)
    def add(R,v):
        v=residual(R,v); j=next(i for i,x in enumerate(v) if x)
        rows=[(i,tuple((x-b[j]*y)%p for x,y in zip(b,v))) for i,b in R]
        return tuple(sorted(rows+[(j,v)]))
    seen=set();leaves=[];killed=0;extra={}
    def visit(R):
        nonlocal killed
        if R in seen:return
        seen.add(R);best=None
        for t,gaps in cons:
            if residual(R,t)!=zero:continue
            ext={residual(R,gap) for gap in gaps}
            if zero in ext:continue
            if best is None or len(ext)<len(best):best=ext
            if not best:break
        if best is None:
            for L in lazy:
                path=witness(g,chords,p,R,L)
                if path is None:continue
                t,gaps=walk_forms(path,chords)
                assert residual(R,t)==zero
                best={residual(R,gap) for gap in gaps}
                assert zero not in best
                extra[R]=path
                break
        if best is None:leaves.append(R);return
        if not best:killed+=1
        for w in sorted(best):visit(add(R,w))
    visit(())
    # Each leaf is the universal quotient satisfying identities forced on its
    # branch. Some further quotients may create new cycles; the leaves bound
    # surviving voltage ranks from above, regardless of the target dimension.
    return dict(name=name,p=p,lengths=lengths,rank=rank,chords=chords,
                constraints=len(cons),visited=len(seen),dead=killed,
                dimensions=dict(Counter(rank-len(R) for R in leaves)),leaves=leaves,
                lazy=list(lazy),extra_witnesses=[(R,path) for R,path in extra.items()])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('name');ap.add_argument('p',type=int)
    ap.add_argument('out',type=Path);ap.add_argument('--lengths',nargs='+',type=int,default=[4,8,16])
    ap.add_argument('--lazy',type=int,nargs='*',default=[])
    a=ap.parse_args();r=search(a.name,a.p,a.lengths,a.lazy);a.out.write_text(json.dumps(r));print({k:v for k,v in r.items() if k not in ('leaves','extra_witnesses')})
