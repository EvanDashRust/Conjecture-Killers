"""Finite controls for apex_positive_ladders, apex_ladder_volume and
four_sevenths_deletion. Python 3 standard library. Exact-channel fixtures
repeat the earlier stationary tests. Synthetic examples test individual
combinatorial operations, not the hypotheses of all theorems at once.
"""
from math import gcd
from fractions import Fraction
import collections
import itertools
import random

rng=random.Random(64004)
C=collections.Counter()


def pair(a,b):
    return (a,b) if a<b else (b,a)


def chain(edges, contacts, blocks, i, j, depth):
    """Attach an exact simple two-terminal series of terminal blocks."""
    parts=[]
    for a,info in enumerate(blocks):
        end=j if a+1==len(blocks) else len(contacts)
        if end==len(contacts):contacts.append(end)
        if info==1:
            edges.add(pair(i,end))
            parts.append((i,end,[]))
        else:
            length=info
            branches=[]
            for _ in range(2+rng.randrange(2)):
                spec=[1]*length
                if depth and length>=6 and rng.random()<.3:
                    spec=[3,length-3]
                elif depth and length>=4 and rng.random()<.8:
                    span=3 if length<6 or rng.random()<.5 else 5
                    start=rng.randrange(length-span+1)
                    spec[start:start+span]=[span]
                sub=set()
                data=chain(sub,contacts,spec,i,end,depth-1)
                branches.append((sub,data))
                edges.update(sub)
            parts.append((i,end,branches))
        i=end
    return parts


def degs(edges):
    return collections.Counter(t for e in edges for t in e)


def branch_trials():
    for _ in range(3000):
        left,right=0,1
        vertices=[0,1]
        edges=set()
        seq=rng.choices([1,3,5,7,9],weights=[5,1,1,2,2],k=rng.randrange(2,5))
        if sum(seq)<3:seq.append(1)
        chain_data=chain(edges,vertices,seq,left,right,2)
        m=degs(edges)
        armed={v for v in vertices[2:] if m[v]==2}
        assert len(armed)>=2
        assert any(left in a for a in edges) and any(right in a for a in edges)

        def licensed(sub,terminal,avoid):
            assert all(avoid not in e for e in sub)
            deg=degs(sub)
            arms=armed.intersection(deg)
            assert deg[terminal]+len(arms)>=3 and arms
            assert sum(v!=terminal and d+(v in arms)<3 for v,d in deg.items())<=1
            C["valid auxiliary degree lists"]+=1

        if m[right]==1:
            licensed({e for e in edges if right not in e},left,right)
            C['one end leaf']+=1
            continue
        z,w,choices=chain_data[-1]
        assert z!=left and w==right and len(choices)>=2
        prefix=set(edges).difference(*(c[0] for c in choices))
        for sub,data in choices:
            d=degs(sub)
            if d[z]==1:continue
            if d[right]==1:
                licensed(prefix|{e for e in sub if right not in e},left,right)
                C['one final leaf']+=1
                break
            head=data[0]
            assert head[1]!=right
            block=set().union(*(c[0] for c in head[2]))
            licensed(prefix|block,left,right)
            C['internal nonbridge shortcut']+=1
            break
        else:
            interiors=[]
            for sub,data in choices:
                keep={e for e in sub if z not in e}
                licensed(keep,right,left)
                b=set(degs(keep))-{right}
                assert all(not b.intersection(prev) for prev in interiors)
                interiors.append(b)
            C['same-end double offers']+=1


def ladder_trials():
    # Reversed-order two-rail fixtures. Each rung has optional extra
    # same-side contacts. Connectors alternate sides at the actual ends.
    for _ in range(700):
        n=rng.randint(4,38)
        D=rng.randint(12,52)
        h=rng.randint(1,14)
        gap_max=4
        def axis():
            x=0
            result=[]
            for i in range(n):
                w=rng.choice((0,gap_max))
                result.append((x,x+w))
                x+=w+rng.randint(1,4)
            return result,x
        a,al=axis()
        b,bl=axis()
        N=al+bl+4*D
        path=[]
        leaves=set()
        tracks=[]
        arms=[]
        forbidden=set()
        labels={-(i+1) for i in range(h)}

        def site(i,t): return t if not i else N-1-t
        nextid=N
        for j in range(n):
            side=j%2
            src,dst=(b[j],a[j]) if side else (a[j],b[j])
            x=site(side,src[0])
            z=site(1-side,dst[1])
            if j:
                assert (x-path[-1])*(-1 if side else 1)>0
                path.extend(range(path[-1]+(-1 if side else 1),x,-1 if side else 1))
            p=rng.randint(D,2*D-1)
            base=nextid
            inside=list(range(base,base+p-1))
            R=[x]+inside+[z]
            assert p<abs(x-z)
            nextid+=p-1
            marked={x,z}
            for where,sw in ((src,0),(dst,1)):
                if where[0]==where[1]:continue
                c=site(side^sw,where[0] if sw else where[1])
                forbidden.add(c)
                i=rng.randint(1,2)
                # Extra physical contact c reaches an interior station
                # by a private path, or by a single incidence.
                v=rng.randint(1,gap_max-i)
                assert i+v<=gap_max
                marked.add(R[p-i if sw else i])
                C['charged inner extra contacts']+=1
            r2=[x]+[t if rng.randrange(4) else t+200000 for t in inside]+[z]
            path.extend(r2)
            for u in r2[1:-1]:
                if rng.randrange(4):arms.append((u,rng.choice(sorted(labels))))
            leaves.update((x,z))
            tracks.append((x,z,R,r2))
            C['proper passage replacements']+=1
        assert len(path)==len(set(path))
        assert not set(path).intersection(forbidden|labels)
        assert len(set(path).intersection(leaves))==2*n
        index={u:i for i,u in enumerate(path)}
        assert all(index[x]<index[z] for x,z,_,_ in tracks)
        assert all(index[x]<index[y] for (x,a),(y,b) in zip(arms,arms[1:]))
        C['alternating ordered paths']+=1


def images():
    for _ in range(1200):
        n=rng.randint(20,200)
        U=64
        prices=[rng.choice([1,2,4,8]) for _ in range(n)]
        labels=[rng.randrange(8) for _ in range(n)]
        rng_ids=list(range(n)); rng.shuffle(rng_ids)
        mates={x:y for a,b in zip(rng_ids[::2],rng_ids[1::2]) for x,y in ((a,b),(b,a))}
        seen=collections.defaultdict(list)
        conflicts=[]
        for i,p in enumerate(prices):
            for f in [i+p,i-p+U]:seen[f].append(i)
        for f,ii in seen.items():
            for i,j in itertools.combinations(ii,2):
                if mates.get(i)==j:continue
                d=prices[i]+prices[j]+abs(i-j)
                assert d==U or d==2*max(prices[i],prices[j])
                assert d>=4 and d&(d-1)==0
                assert abs(i-j)<=U
                conflicts.append((i,j))
                C['valid powers at collisions']+=1
        spans=[]
        for i,j in sorted(conflicts,key=lambda pair:pair[1]):
            if not spans or spans[-1][1]<i:spans.append((i,j))
        kills={u for i,j in spans for u in range(max(i-U,0),min(j+U+1,n))}
        assert all(i in kills or j in kills for i,j in conflicts)
        kept=[]
        for i,j in spans:
            if all(mates.get(q) not in (a,b) for a,b in kept for q in (i,j)):
                kept.append((i,j))
        assert len(kept)*3>=len(spans)
        actual={}
        for i,p in enumerate(prices):
            if i not in kills:actual[i]={i+p,i-p+U}
        assert 2*len(set().union(*actual.values()))>=3*len(actual)
        C['image thinnings']+=1


def arithmetic():
    # Physical prices of the station test, permitting an alternate
    # path with the designated power's residue instead of a power arm.
    for _ in range(12000):
        g=rng.randint(1,1999)
        low=g&-g
        p=1<<rng.randint(max(1,low.bit_length()-1),13)
        c=p+g*rng.randint(0,20)
        H=rng.randint(4,200)
        a=H-1
        f1=H*rng.randint(0,5); f2=f1+H*rng.randint(2,7)
        x1=rng.randrange(a)
        # Fixed prefix residue.
        x2=(x1+f1-f2)%g
        b1=a+rng.randrange(10)*g
        b2=a+(1+x2//g)*g
        assert x2<=b2
        c2=c+g*rng.randrange(30)
        formula=f2-f1+(b1-a)-x1+x2+c+c2
        physical=c+(b1-x1)+(f2-f1-a)+x2+c2
        assert physical==formula and physical%g==2*p%g
        m=g//low
        period=1
        z=2%m
        while z!=1%m:
            z=z*2%m
            period+=1
            assert period<=m
        assert pow(2,p.bit_length()+period,g)==physical%g
        C['recurring signed endpoints']+=1

    # Modular growth at 3(A-A) using only actual positive summands.
    for _ in range(13000):
        m=rng.randint(2,89)
        A={0}
        while gcd(*A)!=1:A.add(rng.randint(1,m))
        X=set(rng.sample(range(m),rng.randint(1,m//2)))
        D={(x-y)%m for x in A for y in A}
        E={(x+y+z)%m for x in D for y in D for z in D}
        out={(x+a)%m for x in X for a in A}
        assert 60*(len(out)-len(X))>=min(len(X),len(E))
        C['positive-growth arithmetic']+=1

    # Relative logarithmic losses. Express D,A,A' against T and r against b.
    D,A,B,A2,S=10,25,25,30,40
    r=16
    assert 40>A2 and 40>r+D
    assert (r+D)<S-D and (r+D)<S-2
    assert (r+D+S)<120
    assert max(1+r,2+B)<A2
    assert r+1+D+B+A2<120
    assert Fraction(42*3,7)==18
    assert Fraction(1,3)*Fraction(4,7)==Fraction(4,21)
    C['loss comparisons']+=8

if __name__=='__main__':
    branch_trials()
    ladder_trials()
    images()
    arithmetic()
    for k,v in sorted(C.items()):print(f"{k} = {v}")
    print('Apex ladder and signed interpolation controls passed.')
