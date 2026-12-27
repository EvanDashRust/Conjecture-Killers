"""Local arithmetic checks for pentagon_coverage.md and pentagon_singleton.md.
Standard library only. This is a proof-table replay, not a graph-order search.
"""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter


def price_sets(n, edges, sockets):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    def prices(s,t):
        ans=set()
        def dfs(P):
            v=P[-1]
            if v==t:
                ans.add(len(P)-1)
                return
            for w in adj[v]:
                if w not in P:
                    dfs(P+[w])
        dfs([s])
        return tuple(sorted(ans))
    return {(s,t):prices(s,t) for s,t in combinations(sockets,2)}


def dyadic(n):
    return n>=4 and n&(n-1)==0


def costs(turns):
    values={len(turns)}
    for i in turns:
        values={x+y for x,y in product(values,menus[i])}
    return values


def hit(turns):
    return any(map(dyadic,costs(turns)))


def blocks():
    outer=[(i,(i+1)%5) for i in range(5)]
    P=price_sets(5,outer,range(5))
    X=price_sets(7,outer+[(0,5),(5,6),(6,2)],(1,3,4,5,6))
    T={'A':[(3,4),(5,6)],'B':[(1,j) for j in (3,4,5,6)],
       'C':[(3,6),(4,5)],'D':[(3,5),(4,6)]}
    m={'U':(0,),'G':(1,4),'T':(2,3),'A':(1,4,5),
       'B':(2,3,5,6),'C':(2,4,5),'D':(3,4,6)}
    for (i,j),val in P.items():
        assert val==m['G' if j-i in (1,4) else 'T']
    for k,pairs in T.items():
        for e in pairs:
            assert X[e]==m[k]
    def typ(i,j):
        return next(k for k in T if tuple(sorted((i,j))) in T[k])
    for i,j in T['D']:
        for a,b in [(i,j),(j,i)]:
            for s in {1,3,4,5,6}-{a,b}:
                if typ(a,s)=='A':
                    assert typ(b,s)=='C'
    print('physical P,X pairs',len(P),len(X))
    return m


def old_checks():
    allowed=[''.join(x) for x in combinations_with_replacement('GTABCD',2)
             if not hit(x)]
    assert allowed==['GD','AD']
    for k in 'GTABCD':
        assert hit('U'+k) or 3 in costs('U'+k)
    print('parallel exceptions',allowed)
    for t in range(5):
        assert hit('G'*(4-t)+'T'*t)
    for h in (3,4,6,7):
        assert hit('T'+'G'*(h-1))
    for h in range(3,9):
        assert hit('TT'+'G'*(h-2))
        if h>=4:
            assert hit('TTT'+'G'*(h-3))
    for t in (0,1):
        count=0
        for h in range(3,10):
            for c in combinations_with_replacement('GABCD',h-t):
                if c.count('C')+c.count('D')>1 or h-t-c.count('G')<2-t:
                    continue
                assert hit('T'*t+''.join(c)),(t,c)
                count+=1
        print('original small turns at T count',t,'checked',count)
    for x in 'ABCD':
        for h in (4,5):
            assert hit('TT'+x+'G'*(h-3))
    for x in 'GAB':
        assert hit('TTTGG'+x)
    print('exceptional T counts and X turns passed')


def singleton_checks():
    # Verify all finite exceptions used in the singleton proof.
    miss={i:[] for i in range(4)}
    seen=Counter()
    for h in range(3,11):
        for t in range(min(3,h-1)+1):
            for turns in combinations_with_replacement('GAB',h-1-t):
                x=turns.count('A')+turns.count('B')
                a=turns.count('A')
                b=turns.count('B')
                w='U'+'T'*t+''.join(turns)
                ok=hit(w)
                seen[t]+=1
                if t==0 and x>=2 and not ok:
                    assert (h==3 and a==b==1) or (h==6 and b==0)
                    miss[t].append(w)
                if t==1 and not ok:
                    assert h not in (4,5,6)
                    if x:
                        assert h in (3,7) and x==a==1
                        miss[t].append(w)
                if t==2 and (x<=1 or h<=5) and not ok:
                    assert h==4 and b==0
                    miss[t].append(w)
                if t==3 and x<=1 and b==0 and not ok:
                    assert h==4
                    miss[t].append(w)
    for h in range(3,7):
        for x in 'GABCD':
            if h>=4:
                assert h==4 or hit('UTT'+x+'G'*(h-4))
    assert hit('UTTCGGG')
    for t in (3,4):
        assert hit('U'+'T'*t+'G'*(5-t))
    for x in 'AB':
        assert hit('UT'+x+'G'*2)
    assert hit('UBC') and hit('UBGGGG')
    print('singleton small turns by T count',dict(seen))
    print('retained small exceptions',miss)


def arrows():
    # Three different U-neighbors. Each arrow picks a different
    # neighbor as its target. A middle may be the remaining neighbor
    # or one of up to three other names. Test possible coincidences.
    counts=Counter()
    for to in product(range(3),repeat=3):
        if any(to[i]==i or to[to[i]]==i for i in range(3)):
            continue
        for mid in product(range(6),repeat=3):
            if any(mid[i] in (i,to[i]) for i in range(3)):
                continue
            # At a neighbor, the initial incidence on the outgoing
            # arrow cannot also be its final incidence on the incoming.
            if any(mid[i]==mid[to[i]] for i in range(3)):
                continue
            if sum(x>=3 for x in mid)>=2:
                i=next(i for i in range(3) if mid[i]>=3 and mid[to[i]]>=3)
                q=to[i]
                assert len(set((i,mid[i],q,mid[q],to[q])))==5
                counts['six-cycle']+=1
            else:
                edges={tuple(sorted(e)) for i in range(3)
                       for e in ((i,mid[i]),(mid[i],to[i]))}
                assert set(combinations(range(3),2))<=edges
                counts['triangle']+=1
    print('arrow configurations',dict(counts))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    menus=blocks()
    old_checks()
    singleton_checks()
    arrows()
