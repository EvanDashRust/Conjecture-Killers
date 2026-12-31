"""Bounded controls for the interior-turn projection and its cutoff arithmetic."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from random import Random
from functools import lru_cache


def dominance_tests():
    cases=sets=0
    for n in range(2,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            adj=[[] for _ in range(n)]
            for j,(v,w) in enumerate(pairs):
                if mask>>j&1:
                    adj[v].append(w)
                    adj[w].append(v)
            d=list(map(len,adj))
            if min(d)==0:continue
            mass=sum(d)
            A=[v for v in range(n) if 4*sum(d[w]<=d[v] for w in adj[v])>=d[v]]
            assert 3*sum(d[v] for v in A)>=mass
            pm={}
            for i in A:
                for j in A:
                    p=[F(0)]*n
                    p[i]=F(d[i],mass)
                    bound=min(d[i],d[j])
                    vals=[]
                    for l in range(1,7):
                        q=[sum((p[w]/d[w] for w in adj[v]),F(0)) for v in range(n)]
                        if l%2==0:vals.append(q[j])
                        p=[q[v] if d[v]<=bound else F(0) for v in range(n)]
                    pm[i,j]=vals
            for m in range(1,1<<len(A)):
                S=[v for i,v in enumerate(A) if m>>i&1]
                t=F(sum(d[v] for v in S),mass)
                for k in range(1,4):
                    lower=t**(3*k-1)/2**(k*(4+7*(k-1).bit_length()))
                    assert sum(pm[v,w][k-1] for v in S for w in S)>=lower
                sets+=1
            cases+=1
    print("Stationary dominance on graphs, endpoint sets, lengths 2,4,6",cases,sets)


def prefix(a,b):
    k=0
    for x,y in zip(a,b):
        if x!=y: break
        k+=1
    return k


def group_tests():
    # Use smaller working parameters so that nonterminal group splits and
    # collisions both occur in the finite tests.
    rng=Random(31237)
    eta,sigma,xi=F(1,3),F(2,5),F(1,100)
    stats=Counter()
    for _ in range(64):
        rnglist=[tuple(rng.randrange(2) for _ in range(rng.randrange(12))) for _ in range(30)]
        ports=[rng.choice(rnglist) for _ in range(240)]
        groups=[]
        discarded=[]
        def rec(items,root,r):
            if not items:return
            assert all(ports[i][:len(root)]==root and len(ports[i])-len(root)<=r for i in items)
            if r<1:
                groups.append((root,items))
                return
            small=[i for i in items if 2*(len(ports[i])-len(root))<=r]
            rec(small,root,r/2)
            rem=set(items)-set(small)
            size=len(rem)
            t=len(root)+(eta*r//2)+1
            while rem:
                if len(rem)<xi*size:
                    discarded.extend(rem)
                    break
                key,num=Counter(ports[i][:t] for i in rem).most_common(1)[0]
                if num<=sigma*len(rem):
                    groups.append((root,list(rem)))
                    break
                sub=[i for i in rem if ports[i][:t]==key]
                rec(sub,key,(1-eta/2)*r)
                rem.difference_update(sub)
        rec(list(range(len(ports))),(),F(11))
        assert sorted(discarded+[i for _,g in groups for i in g])==list(range(len(ports)))
        for root,g in groups:
            for i in g:
                bad=0
                for j in g:
                    if j==i:continue
                    a,b=ports[i][len(root):],ports[j][len(root):]
                    if prefix(a,b)>eta*min(len(a),len(b)):
                        bad+=1
                assert bad<=sigma*len(g)
                stats['checks']+=1
                stats['bad']+=bad
            stats['groups']+=1
    print("Tree groups, tested contacts, individual forbidden ordered pairs",
          stats['groups'],stats['checks'],stats['bad'])


def payment_tests():
    cases=0
    for B in (1,2,3,4,15,20,100):
        k0=1024*B
        eta=F(1,256*B)
        for w in [F(i,5) for i in range(5,307)]:
            P=1
            while P<(1+eta)*k0*w:P*=2
            k=2*(P//(2*(1+eta)*w))
            assert k0<=k<2*k0
            for q in (2,3,4,8,64,1024):
                s=q*k*w*(1-2*eta-2*(1+eta)/k)
                assert s>=2*B
                assert 0<=q*P-s<=s/(2*B)
                cases+=1
    print("Power calibration and terminal and interior turn payments",cases)


if __name__=="__main__":
    dominance_tests()
    group_tests()
    payment_tests()
    print("No large projection or global exclusion evaluated")
