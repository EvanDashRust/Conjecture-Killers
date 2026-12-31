"""Bounded cases and circular profiles for shared_closure.md.
Python 3.10 or newer, no packages. The two checks from check_shared_window.py
used here are purely the length predicate and a finite maximum-weight clique.
"""
from functools import lru_cache
from itertools import combinations
from check_shared_window import forbidden, narrow, clique

def profile(width, reject_price_one=False):
    # Normalize a=43. d-p>=62-width, d+p<=63.
    # Center span <=17; rotate least center to 0 or 1.
    ans=0
    for lo in [0,1]:
        R=[(c,d,p) for c in range(lo,lo+18)
              for p in range(1+int(reject_price_one),4)
              for d in range(62-width+p,64-p) if (d-c)%2==0]
        ans=max(ans,clique(R)[0])
    return ans

def angle_cases(a,long_only,ceiling):
    m=4*a-1
    V=[(c,d,p) for c in range(2*m) for p in (1,2,3)
                  for d in range(a+p+1,2*a)
                  if (c-d)%2==0 and not forbidden(d+p)
                     and not forbidden(m-d+p)
                     and (not long_only or d>=2*a-p)]

    def record(v):
        c,d,p=v
        return (c-d)//2%m,(c+d)//2%m,p

    # Every cycle through exactly these ears uses one of the two
    # consecutive pairings of the ends in circular order.
    def passes(F):
        k=len(F)
        P=sorted((x,i) for i,(u,v,p)in enumerate(F) for x in [u,v])
        if any(x[0]==y[0] for x,y in zip(P,P[1:])):return False
        occ=[[] for _ in F]
        for i,(x,j) in enumerate(P):occ[j].append(i)
        for parity in [0,1]:
            j=0;count=0
            while True:
                j=sum(occ[P[j][1]])-j
                j=(j+(1 if j%2==parity else -1))%(2*k)
                count+=1
                if j==0:break
            if count==k:
                L=sum(r[2] for r in F)
                L+=sum((P[(i+1)%(2*k)][0]-P[i][0])%m
                       for i in range(parity,2*k,2))
                if forbidden(L):return False
        return True

    def pair(x,y):
        # closed formula for the same two-ear test
        c=abs(x[0]-y[0]);c=min(c,2*m-c)
        b=abs(x[1]-y[1]);s=x[1]+y[1];p=x[2]+y[2]
        if c==b or c==s:return False
        if c<b:return not forbidden(b+p)
        if c<s:return not (forbidden(c+p) or forbidden(m-c+p))
        return not forbidden(m-s+p)

    checks=sum(1 for x in V if x[0] in [0,1] for y in V
               if pair(x,y)==passes([record(x),record(y)]))
    assert checks==len(V)*sum(x[0] in [0,1] for x in V)
    # Search all families heavier than the claimed ceiling. Rotate
    # any record of smallest price to doubled center 0 or 1.
    nodes=0;size_cache=0
    for x in V:
        if x[0] not in [0,1]:continue
        W=[v for v in V if v[2]>=x[2] and pair(x,v)]
        W.sort(key=lambda v:-v[2])
        T=[sum(1<<j for j,v in enumerate(W[:i]) if pair(w,v))
           for i,w in enumerate(W)]
        weights=[1+int(v[2]==1) for v in W]
        records=[record(v) for v in W]
        # Maximum weight of a pair-compatible subset. Iterative
        # deletion for the exclusion branch keeps the call stack short.
        cache={0:0}
        def upper(S):
            if S in cache:return cache[S]
            rest=S;best=0
            while rest:
                i=rest.bit_length()-1
                best=max(best,weights[i]+upper(rest&T[i]))
                rest^=1<<i
                if rest in cache:
                    best=max(best,cache[rest]);break
            cache[S]=best
            return best

        def enumerate_bad(S,F,z):
            nonlocal nodes
            nodes+=1
            assert z<=ceiling,(a,F)
            while S and z+upper(S)>ceiling:
                i=S.bit_length()-1;S^=1<<i
                if z+weights[i]+upper(S&T[i])<=ceiling:continue
                if all(passes(Y+(records[i],))
                       for k in range(2,len(F)+1)for Y in combinations(F,k)):
                    enumerate_bad(S&T[i],F+(records[i],),z+weights[i])
        enumerate_bad((1<<len(W))-1,(record(x),),1+int(x[2]==1))
        size_cache+=len(cache)
    print('m, long only, cap, vertices, direct pair checks, nodes, bound states',
          m,long_only,ceiling,len(V),checks,nodes,size_cache)

def eleven():
    m=11
    g=[set() for _ in range(2*m)]
    # B occupies 0..10, private A sites use 11+i
    for i in range(m):
        g[i].add((i+1)%m);g[i].add((i-1)%m)
    counts=[0]*14
    def can_add(a,b):
        if a==b or a in g[b]:return False
        def visit(x,d,U):
            if x==b:return not forbidden(d+1)
            return all(visit(y,d+1,U|1<<y) for y in g[x] if not U>>y&1)
        return visit(a,0,1<<a)
    def add(a,b):
        g[a].add(b);g[b].add(a)
    def remove(a,b):
        g[a].remove(b);g[b].remove(a)
    def chords(L,k):
        assert k>0,'a completion survives'
        for i,(a,b) in enumerate(L):
            if len(L)-i<k:break
            if len(g[a])!=2 or len(g[b])!=2 or not can_add(a,b):continue
            counts[13]+=1
            add(a,b)
            chords(L[i+1:],k-1)
            remove(a,b)
    def visit(i,prev,U,miss):
        counts[i]+=1
        if i==m:
            if len(miss)<2 or not can_add(prev,0):return
            add(prev,0)
            counts[12]+=1
            F=miss.union({j for j in range(m) if not U>>j&1})
            assert len(F)==2*len(miss)
            options=[]
            for a in F:
                b=(a//m)*m+(a+5)%m
                if b in F:options.append((a,b))
            chords(options,len(miss)-2)
            remove(prev,0)
            return
        a=i+m
        add(prev,a)
        visit(i+1,a,U,miss|{a})
        for b in range(m):
            if not U>>b&1 and can_add(a,b):
                add(a,b)
                visit(i+1,a,U|1<<b,miss)
                remove(a,b)
        remove(prev,a)
        for b in range(m):
            if not U>>b&1 and can_add(prev,b):
                add(prev,b)
                visit(i+1,b,U|1<<b,miss)
                remove(prev,b)
    visit(1,0,1,set())
    print('m=11 prefix counts, rim closures, extra accepted chords',counts[1:])

if __name__=='__main__':
    for h in range(1,21):
        x=narrow(h)
        assert 2*x<=h+6
    assert narrow(20)==10 and narrow(3)==4
    values=[profile(w) for w in range(1,14)]
    assert values==[2,2,3,3,5,5,5,5,5,8,8,8,8]
    # For width 14..18 use the preceding 20-value bound of 10
    assert profile(6,True)<5 and profile(13,True)<8
    print('ordinary width table through 13',values)
    angle_cases(43,True,10)
    angle_cases(11,False,8)
    eleven()
