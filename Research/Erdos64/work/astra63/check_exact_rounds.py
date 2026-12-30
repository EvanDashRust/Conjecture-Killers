"""Finite topology, conflict and shifted-walk controls for exact_rounds.md.

Standard Python. These are independent of any conjectural host.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, pairwise, product
from random import Random

rng = Random(640529)


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def edge(a, b):
    return tuple(sorted((a, b)))


def graph(edges):
    G = {}
    for i,j in edges:
        G.setdefault(i,set()).add(j)
        G.setdefault(j,set()).add(i)
    return G


def paths(G, x, y):
    stack = [(x,)]
    while stack:
        p = stack.pop()
        if p[-1] == y:
            yield p
        else:
            stack.extend(p+(v,) for v in G[p[-1]] if v not in p)


# A leaf is a bridge, a tuple of two series strings is a parallel decision.
@lru_cache(None)
def blocks(n):
    if n==1:return (None,)
    if n<3 or dyadic(n):return ()
    arms=[(None,*seq,None) for seq in chains(n-2)]
    return tuple(combinations_with_replacement(arms,2))


@lru_cache(None)
def chains(n):
    if n==0:return ((),)
    return tuple((B,*tail) for j in range(1,n+1) for B in blocks(j) for tail in chains(n-j))


def instantiate(B, s, t, new):
    """Produce edges and decomposed route choices carrying unused components."""
    if B is None:return {edge(s,t)}, [((s,t),[])]
    parts=[]
    for chain in B:
        sites = [s, *(next(new) for _ in chain[1:]), t]
        C = [instantiate(U,x,y,new) for U,(x,y) in zip(chain,pairwise(sites))]
        edges=set().union(*(e for e,_ in C))
        routes=[]
        for choices in product(*(opt for _,opt in C)):
            p=(s,)+tuple(v for a,_ in choices for v in a[1:])
            unused=[a for _,off in choices for a in off]
            routes.append((p,unused))
        parts.append((edges,routes))
    out=[]
    for side,(es,rs) in enumerate(parts):
        other=parts[1-side][0]
        V=set(graph(other))-{s,t}
        for p,unused in rs:out.append((p,[((s,t),V),*unused]))
    return parts[0][0] | parts[1][0],out


def exact_graphs():
    tested=Counter()
    for length in (3,5,6,7,9):
        for B in blocks(length):
            G,choices=instantiate(B,0,1,iter(range(2,1000)))
            A=graph(G)
            assert {p for p,_ in choices}==set(paths(A,0,1))
            assert all(len(p)-1==length for p,_ in choices)
            tested['blocks']+=1
            for p,unused in choices:
                seen=set(p)
                eligible={}
                for j,((s,t),V) in enumerate(unused):
                    assert not seen & V and {s,t}<=set(p)
                    seen |= V
                    assert sum(len(A[v])==2 for v in V)>=2
                    gap=abs(p.index(s)-p.index(t))
                    assert 3<=gap<=length and not dyadic(2*gap)
                    for v in (s,t):eligible.setdefault(v,[]).append(j)
                assert seen==set(A)
                assert all(v in eligible or len(A[v])==2 for v in p[1:-1])
                for chosen in product(*eligible.values()):
                    # A joint of consecutive parallel decisions receives only
                    # one assigned arm, even when it has more than one option.
                    matched=set()
                    for j,k in Counter(chosen).items():
                        assert k<=2
                        if k==2:
                            assert matched.isdisjoint(unused[j][0])
                            matched.update(unused[j][0])
                    stats_key='multiple offers' if len(set(eligible))<sum(map(len,eligible.values())) else 'unique offers'
                    tested[stats_key]+=1
                tested['route choices']+=1
                tested['unused branches']+=len(unused)
    print('exact binary expansion',dict(tested))


def pieces(edges):
    """Merge edges lying on cycles after terminal deletions, within one old class."""
    A=graph(edges)
    parts=[{e} for e in edges]
    for a,b in edges:
        for p in paths(A,a,b):
            if len(p)==2:continue
            C={edge(a,b)} | {edge(u,v) for u,v in pairwise(p)}
            keep=[]
            for B in parts:
                if B&C:C |= B
                else:keep.append(B)
            parts=keep+[C]
    return parts


def ancestry():
    networks=[
        list(combinations(range(4),2)),
        [(0,1),(0,1),(0,1)],
        [(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,3)],
        [(0,1),(1,2),(2,0),(2,3),(3,4),(4,2)],
        [(0,1),(1,2),(2,0)]
    ]
    stats=Counter()
    choices=[None,*blocks(3),*blocks(5)]
    for macro in networks:
        P=sorted(graph(macro))
        for _ in range(8):
            new=iter(range(50,5000))
            old=[]
            for s,t in macro:
                B=rng.choice(choices[1:] if macro.count((s,t))>1 else choices)
                old.append(instantiate(B,s,t,new)[0])
            info=[]
            for i,(s,t) in enumerate(macro):
                info.append({(a,b):pieces({e for e in old[i] if
                                   not set(e)&({s} if a else set()) and
                                   not set(e)&({t} if b else set())})
                             for a,b in product([0,1],repeat=2)})
            for decisions in product([0,1],repeat=len(P)):
                cut={x for x,b in zip(P,decisions) if b}
                failed=[]
                touched=set()
                for i,(s,t) in enumerate(macro):
                    if len(old[i])==1 or rng.randrange(3):continue
                    failed.append(i)
                    if touched.isdisjoint({s,t}):touched.update([s,t])
                cut.update(touched)
                parts=[(i,es) for i,(s,t) in enumerate(macro)
                       for es in info[i][s in cut,t in cut]]
                E=graph((v,-1-j) for j,(_,es) in enumerate(parts) for v in graph(es))
                todo=[v for v in E if len(E[v])<2]
                while todo:
                    v=todo.pop()
                    if v not in E:continue
                    for w in E.pop(v):
                        E[w].remove(v)
                        if len(E[w])<2:todo.append(w)
                for j,(i,es) in enumerate(parts):
                    if -1-j in E:
                        assert es==old[i] and E[-1-j]==set(macro[i]) and i not in failed
                        stats['survivors']+=1
                stats['cut tests']+=1
                stats['failed center flags']+=len(failed)
    print('two-port ancestry',dict(stats))


def matchings(ids):
    if not ids:
        yield {}
        return
    first=ids[0]
    yield from matchings(ids[1:])
    for i,v in enumerate(ids[1:]):
        for rest in matchings(ids[1:i+1]+ids[i+2:]):
            yield rest|{v:first,first:v}


def conflicts():
    # All possible matching conflicts among eight sites. Only intervals
    # with distinct resources at their two ends can serve as witnesses.
    stats=Counter()
    for mates in matchings(list(range(8))):
        stats['matchings']+=1
        family=[(i,j) for i,j in combinations(range(8),2) if j!=mates.get(i)]
        for order in [family,rng.sample(family,len(family))]:
            used=set()
            taboo=set()
            for i,j in order:
                span=set(range(i,j+1))
                if not used.isdisjoint(span):continue
                if {i,j}&taboo:continue
                used |= span
                taboo.update([mates.get(i),mates.get(j)])
            for i,j in family:
                span=set(range(i,j+1))
                assert not (used|taboo).isdisjoint(span)
                if used.isdisjoint(span):stats['needed mate exclusions']+=1
    assert stats['needed mate exclusions']
    print('resource thinning',dict(stats))


def walk_windows():
    # The three rails make a sparse graph of girth 147. Two dyadic test
    # distances use the same 128-step stationary window.
    edges=[]
    cursor=2
    for size in (73,74,75):
        edges.extend(pairwise([0,*range(cursor,cursor+size-1),1]))
        cursor+=size-1
    G=graph(edges)
    m=len(edges)
    def extend(w,wt):
        if len(w)==129:
            assert len(w)==len(set(w))
            yield w,wt
        else:
            ns=G[w[-1]]-{w[-2]}
            for v in ns:yield from extend(w+(v,),wt/len(ns))
    W={w:wt for v in G for u in G[v]
       for w,wt in extend((v,u),Fraction(1,2*m))}
    assert sum(W.values())==1 and all(W[w[::-1]]==q for w,q in W.items())
    spans={}
    for v in G:
        stack=[(v,)]
        while stack:
            p=stack.pop()
            if len(p)>1:spans.setdefault((v,p[-1]),set()).add(len(p)-1)
            if len(p)<=128:
                for w in G[p[-1]]-{p[-2] if len(p)>1 else -1}:
                    stack.append(p+(w,))
    stats=Counter()
    for trial in range(100):
        pairs=[(8,14)]
        if trial:
            pairs.extend([(35,41),(89,95),(166,172)])
        marks={8:8,14:2}
        def legal(x,price):
            return all(not dyadic(price+q+d) for y,q in marks.items()
                       for d in spans.get((x,y),()))
        if trial:
            for x,y in pairs[1:]:
                if legal(x,8) and legal(y,2):marks.update({x:8,y:2})
            for v in rng.sample(list(G),14):
                cost=rng.choice((1,2,4,8))
                if len(G[v])==2 and v not in marks and legal(v,cost):marks[v]=cost
        taboo=set(rng.sample(list(G),trial%4))
        prob=Fraction()
        hits=Fraction()
        forced={}
        low=Counter()
        alpha=Fraction(len(marks),m)
        for w,wt in W.items():
            if not taboo.isdisjoint(w):continue
            H=[w[128-q] for q in (1,2,4,8) if marks.get(w[128-q])==q]
            if not H:continue
            assert len(H)<=2
            if len(H)>1:
                assert tuple(reversed(H)) in pairs
                stats['matching collisions']+=1
            prob+=wt
            hits+=wt*len(H)
            for D in (32,64):
                t=128-D
                key=(D,w[:t+1])
                assert forced.setdefault(key,w[t+1])==w[t+1]
                assert not any(marks.get(w[128-2*D+q])==q for q in (1,2,4,8))
                if len(G[w[t]])==2:low[D]+=wt
                else:stats['forced branch steps']+=1
        assert 0<=hits-prob<=alpha/4
        if trial==0:assert hits-prob==alpha/4
        beta=Fraction(sum(len(G[v]) for v in taboo),2*m)
        assert prob>=3*alpha/4-4*129*beta
        low_mass=Fraction(sum(1 for v in G if len(G[v])==2 and v not in taboo),m)
        assert all(2*low[D]<=low_mass for D in (32,64))
        stats['assignments']+=1
    assert stats['forced branch steps'] and stats['matching collisions']
    print('stationary windows',len(W),dict(stats))


if __name__=='__main__':
    exact_graphs()
    ancestry()
    conflicts()
    walk_windows()
    deficit=Fraction(8,3)*(Fraction(1,1024)+Fraction(5,4096))+Fraction(5,512)
    assert deficit<Fraction(54,1000)
    print('deficit fraction bound',deficit)
