"""Exact four-terminal transfer for block occurrences and separable permutations."""
from itertools import combinations,product

def signature(edges,mapping,mandatory=None):
    vertices={v for e in edges for v in e}
    if mandatory is not None and mandatory not in vertices:return None
    adj={v:[] for v in vertices}
    for a,b in edges:adj[a].append(b);adj[b].append(a)
    if any(len(n)!=(1 if v in mapping else 2) for v,n in adj.items()):return None
    ends=set(mapping)&vertices
    pairs=[];seen=set()
    for s in ends:
        if s in seen:continue
        seen.add(s);prev=s;v=adj[s][0]
        while v not in ends:
            if v in seen:return None
            seen.add(v);u,w=adj[v];prev,v=v,(u if w==prev else w)
        if v in seen:return None
        seen.add(v);pairs.append(tuple(sorted([mapping[s],mapping[v]])))
    if seen!=vertices:return None
    return tuple(sorted(pairs))

def atom(top,bottom):
    # Actual ring sockets 4,...,3+top+bottom; auxiliary star after those.
    a=list(range(4,4+top));b=list(range(4+top,4+top+bottom));hub=4+top+bottom
    edges=[(0,a[0]),(1,a[-1]),(2,b[0]),(3,b[-1]),*zip(a,a[1:]),*zip(b,b[1:])]
    # Choose two actual spokes at the mandatory hub.
    out=set()
    for x,y in combinations(a+b,2):
        for mask in range(1<<len(edges)):
            picked=[e for i,e in enumerate(edges) if mask>>i&1]
            sig=signature(picked+[(hub,x),(hub,y)],dict(enumerate(range(4))),hub)
            if sig is not None:out.add(sig)
    return frozenset(out)

def compose(A,B,skew):
    joins=[(1,4),(2,7) if skew else (3,6)]
    remaining=[0,5,6,3] if skew else [0,5,2,7]
    rename={s:i for i,s in enumerate(remaining)}
    out=set()
    for aa,bb in product(A,B):
        edges=list(aa)+[(x+4,y+4) for x,y in bb]
        used={z for e in edges for z in e}
        if any((x in used)!=(y in used) for x,y in joins):continue
        sig=signature(edges+[(x,y) for x,y in joins if x in used],rename)
        if sig is not None:out.add(sig)
    return frozenset(out)

def route(S):
    return any(len(s)==1 and s[0][0]%2!=s[0][1]%2 for s in S)

def main():
    initial=[atom(1,3),atom(2,2),atom(3,1)]
    states={s:f'{i+1}+{3-i}' for i,s in enumerate(initial)}
    expansion=0
    while True:
        old=list(states);previous=len(states)
        for a,b,skew in product(old,old,(False,True)):
            new=compose(a,b,skew)
            if new not in states:
                states[new]=f'({states[a]} {"-" if skew else "+"} {states[b]})'
        expansion+=1
        if previous==len(states):break
    avoid=[states[s] for s in states if not route(s)]
    print('initial',len(set(initial)),'fixed point',len(states),'rounds',expansion,
          'least single-pair menu size',min(sum(len(x)==1 for x in s) for s in states),
          'failure count',len(avoid))
    if avoid:print('an excluded example',min(avoid,key=len))
    else:
        bins={}
        for s in states:
            allowed=tuple((x,y) for x,y in ((0,1),(0,3),(1,2),(2,3)) if ((x,y),) in s)
            assert allowed
            bins[allowed]=bins.get(allowed,0)+1
        print('exact through-menu histogram',sorted(bins.items()))

if __name__=='__main__':main()
