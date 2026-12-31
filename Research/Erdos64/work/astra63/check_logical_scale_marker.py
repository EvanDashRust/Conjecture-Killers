"""Topology controls on synthetic decompositions, ignoring price assumptions, N and dyadics."""
from random import Random
from itertools import combinations

rng=Random(81412)

def one(host):
    nxt=2
    edges=set()
    openings=[]
    serial=[]
    def vertex():
        nonlocal nxt
        x=nxt;nxt+=1
        return x
    def unit(x,y):
        e=tuple(sorted((x,y)))
        assert x!=y and e not in edges
        edges.add(e)
        return {e}
    def raw(a,b,d):
        parallel = d and rng.randrange(3)==0
        roles=set([a,b])
        if parallel:
            slots=[(a,b),(a,b)]
        else:
            c=vertex();e=vertex()
            slots=[(a,c),(a,e),(b,c),(b,e),(c,e)]
            roles|={c,e}
        bag=[]
        chosen=rng.randrange(len(slots)) if d else -1
        for m,(x,y) in enumerate(slots):
            k=0
            if m==chosen or d>=2 and rng.random()<.12:
                k=2 if d==1 and rng.random()<.4 else 1
            if not k:
                part=unit(x,y)
            else:
                blocks=[]
                p=x
                first=True if x in (a,b) else bool(rng.randrange(2))
                last=True if y in (a,b) else bool(rng.randrange(2))
                positions=[x]
                if first:
                    q=vertex()
                    blocks.append(unit(p,q));positions.append(q)
                    p=q
                for j in range(k):
                    q=y if j+1==k and not last else vertex()
                    blocks.append(raw(p,q,d-1));positions.append(q)
                    p=q
                    if j+1<k and rng.randrange(2):
                        q=vertex()
                        blocks.append(unit(p,q));positions.append(q)
                        p=q
                if last:
                    blocks.append(unit(p,y));positions.append(y)
                for i in range(len(blocks)):
                    for r in range(i+1,len(blocks)+1):
                        EE=set().union(*blocks[i:r])
                        VV={w for e0 in EE for w in e0}
                        un=VV-{positions[i],positions[r]}
                        if un:serial.append((frozenset(un),frozenset((positions[i],positions[r]))))
                part=set().union(*blocks)
            bag.append((x,y,part))
        openings.append((roles,bag,parallel))
        E=set().union(*(entry[-1] for entry in bag))
        if not parallel:
            serial.append((frozenset({w for e0 in E for w in e0}-{a,b}),frozenset((a,b))))
        return E
    raw(0,1,2 if host%3 else 1)
    n=nxt;V=set(range(n))
    G=[set() for i in range(n)]
    for a,b in edges:
        G[a].add(b)
        G[b].add(a)
    assert all(len(G[i])>=3 for i in range(2,n)) and len(G[0])==2==len(G[1])
    def grow(R,s):
        out={s}
        q=[s]
        while q:
            z=q.pop()
            for y in G[z]:
                if y in R and y not in out:
                    q.append(y);out.add(y)
        return out
    def bd(U):
        return set().union(*(G[z] for z in U))-U
    assert all(len(grow(V-{s},int(s==0)))==n-1 for s in range(n))
    pairs=triples=0
    for a,b in combinations(V,2):
        W=V-{a,b}
        while W:
            U=grow(W,min(W))
            W-=U
            if U & {0,1}:continue
            # A full side can also be a parallel component between common poles.
            assert bd(U)=={a,b}
            assert (frozenset(U),frozenset((a,b))) in serial,(a,b,U,openings)
            pairs+=1
    for T in combinations(range(2,n),3):
        S=set(T)
        W=grow(V-S,0)
        if 1 not in W:continue
        B=V-W
        if not S<=bd(W):continue
        if not all(len(grow(B-{v},next(iter(B-{v}))))==len(B)-1 for v in B):continue
        E={e for e in edges if e[0] in B and e[1] in B}
        possible=[]
        for roles,bag,par in openings:
            if par or not S<=roles:continue
            used=[part for x,y,part in bag if part&E]
            if used and set().union(*used)==E:
                possible.append(roles)
        assert possible,(S,B,E,openings)
        triples+=1
    return n,pairs,triples

if __name__=='__main__':
    totals=[one(i) for i in range(350)]
    print('synthetic full hosts',len(totals),'maximum order',max(x[0] for x in totals))
    print('two-contact sides',sum(x[1] for x in totals))
    print('three-socket blocks with connected exterior',sum(x[2] for x in totals))
    print('PASS geometry only')
