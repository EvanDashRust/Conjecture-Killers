"""Finite geometric controls for rounded_four.md.
Standard Python 3.10 or newer with assertions enabled.
"""
from itertools import combinations, product
from check_shared_window import forbidden

# A 0 denotes an actual unused chord. The labels 1, 2, 3 are far
# ears built from an adjacent pair of contacts of the other parent.
def cost(p):
    return max(1,p)
def weight(p):
    return 1+int(not p)
def may_touch(p,q):
    return (p==0 and q in (1,2)) or (q==0 and p in (1,2))

def compatible(x,y):
    h=abs(x[0]-y[0])
    b=abs(x[1]-y[1])
    t=cost(x[2])+cost(y[2])
    if h==b and (h==0 or not may_touch(x[2],y[2])):return False
    return (h<=b or h<=t) and not forbidden(max(h,b)+t)

def max_weight(V):
    V=sorted(V,key=lambda x:-x[2])
    W=[weight(x[2]) for x in V]
    T=[sum(1<<j for j,y in enumerate(V[:i])if compatible(x,y))for i,x in enumerate(V)]
    cache={0:0}
    def solve(S):
        if S in cache:return cache[S]
        u=S;b=0
        while u:
            i=u.bit_length()-1
            b=max(b,W[i]+solve(u&T[i]))
            u^=1<<i
            if u in cache:
                b=max(b,cache[u]);break
        cache[S]=b
        return b
    return solve((1<<len(V))-1)

def span_caps():
    out=[]
    for w in range(1,19):
        best=0
        for p in range(4):
            q=(0,0,p)
            V=[(c,d,k)for d in range(w)for k in range(4)
               for c in range(-max(w,6),max(w,6)+1)
               if not (d+c)%2 and (d or c>0) and compatible(q,(c,d,k))]
            best=max(best,max_weight(V)+weight(p))
        assert 9*best<=5*w+36
        out.append(best)
    assert out[-1]==10
    print('raw widths 1 through 18',out,flush=True)

# Returns lower bounds on sigma, d-center-offset, v-span-offset, R and T
# in the notation of the accompanying proof.
def profile(w):
    row=[[100]*5 for _ in range(11)]
    total=0
    for k in (0,1):
        V=[(c,d,p) for c in range(k,k+max(w,7)) for p in range(4)
           for d in range(62-w+cost(p),64-cost(p)) if not (c+d)%2]
        for i,x in enumerate(V):
            if x[0]!=k:break
            U=[x]+[z for z in V[i+1:] if compatible(z,x)]
            adj=[sum(1<<k for k,a in enumerate(U[1:j],1) if compatible(a,b))
                 for j,b in enumerate(U)]
            val=[(c-cost(p),c+cost(p),d-cost(p),d+cost(p),weight(p))for c,d,p in U]
            def expand(S,z,cm,cM,am,aM,dm,dM,bm,bM):
                nonlocal total
                total+=1
                assert z<=10
                r=row[z]
                r[0]=min(r[0],bM-dm)
                r[1]=min(r[1],cM-am)
                r[2]=min(r[2],dM-bm)
                r[3]=min(r[3],aM-cm)
                r[4]=min(r[4],cM-cm,aM-am)
                while S:
                    j=S.bit_length()-1;S^=1<<j
                    a,b,d,e,p=val[j]
                    expand(S&adj[j],z+p,min(cm,a),max(cM,a),min(am,b),max(aM,b),
                           min(dm,d),max(dM,d),min(bm,e),max(bM,e))
            c,b,d,e,p=val[0]
            expand((1<<len(U))-2,p,c,c,b,b,d,d,e,e)
    print("width, local families, rows",w,total,row[1:],flush=True)
    return row

def five(q,row,narrow):
    # Width lower bound from the actual span spread.
    lo=[row[x][0]-1 for x in q]
    hi=[16-max(lo[(i+2)%5],lo[(i+3)%5])for i in range(5)]
    if any(x>y for x,y in zip(lo,hi)):return 0
    count=0
    for g in product('PCF',repeat=5):
        a=sum(dict(P=46,C=80,F=110)[x]for x in g)
        b=sum(dict(P=61,C=91,F=158)[x]for x in g)
        if not a<=342<=b:continue
        count+=1
        l,h=lo[:],hi[:]
        for _ in range(6):
            if any(x>y for x,y in zip(l,h)):break
            S,D,V,R,T=zip(*[narrow[6]if x==6 and h[i]<=6 else row[x] for i,x in enumerate(q)])
            lower=sum(dict(P=44,C=86,F=108)[x]for x in g)
            upper=sum(dict(P=63,C=85,F=342)[x]for x in g)
            fail=False
            for i in range(5):
                j=(i+1)%5;k=(i+2)%5
                pair=g[i]+g[j]
                if pair=='PP':
                    h[j]=min(h[j],17-S[i]-S[k],17-R[i]-R[k])
                    l[i]=max(l[i],S[i]+S[k]-1+l[j]-h[k])
                    l[k]=max(l[k],S[i]+S[k]-1+l[j]-h[i])
                if g[i]=='F' and l[i]+l[j]>16:fail=True
                if g[i]=='C' and D[i]+D[j]>-1:fail=True
                if pair in ['PC','CP'] and D[i]+V[j]+D[k]>-1:fail=True
                t=D[j] if pair=='CC' else T[j] if 'C' in pair else R[j]
                lower+=t;upper-=t
            if fail or not lower<=342<=upper:break
            for i in range(5):
                h[i]=min(h[i],16-l[(i+2)%5],16-l[(i+3)%5])
        else:
            assert any(x>y for x,y in zip(l,h)),(q,g,l,h)
    return count

def five_check():
    row,narrow=profile(18),profile(6)
    assert [x[0] for x in row[1:]]==[2,2,3,6,6,6,11,11,11,15]
    assert max(i+j for i in range(1,11) for j in range(1,11)
               if row[i][0]+row[j][0]<=18)==15
    count=0
    for q in product(range(1,11),repeat=5):
        if sum(q)<31 or q!=min(v[i:]+v[:i]for v in [q,q[::-1]]for i in range(5)):continue
        count+=five(q,row,narrow)
    print('preliminary five-cluster configurations checked',count,flush=True)

def angle_cases(a,long_only,ceiling,no_HH=False):
    m=4*a-1
    V=[(c,d,p) for c in range(2*m) for p in (0,1,2,3)
                  for d in range(a+cost(p)+1,2*a) if not(no_HH and p==1)
                  if (c-d)%2==0 and not forbidden(d+cost(p))
                     and not forbidden(m-d+cost(p))
                     and (not long_only or d>=2*a-cost(p))]

    def record(v):
        c,d,p=v
        return (c-d)//2%m,(c+d)//2%m,p

    # Every cycle through exactly these ears uses one of the two
    # consecutive pairings of the ends in circular order.
    def passes(F):
        k=len(F)
        P=sorted((x,i) for i,(u,v,p)in enumerate(F) for x in [u,v])
        dup={i for i in range(2*k-1) if P[i][0]==P[i+1][0]}
        if any(i+1 in dup or not may_touch(F[P[i][1]][2],F[P[i+1][1]][2]) for i in dup):return False
        if k==2 and len(dup)==2:return False
        occ=[[] for _ in F]
        for i,(x,j) in enumerate(P):occ[j].append(i)
        for parity in [0,1]:
            if any(i%2!=parity for i in dup):continue
            j=0;count=0
            while True:
                j=sum(occ[P[j][1]])-j
                j=(j+(1 if j%2==parity else -1))%(2*k)
                count+=1
                if j==0:break
            if count==k:
                L=sum(cost(r[2]) for r in F)
                L+=sum((P[(i+1)%(2*k)][0]-P[i][0])%m
                       for i in range(parity,2*k,2))
                if forbidden(L):return False
        return True

    def pair(x,y):
        # closed formula for the same two-ear test
        c=abs(x[0]-y[0]);c=min(c,2*m-c)
        b=abs(x[1]-y[1]);s=x[1]+y[1];p=cost(x[2])+cost(y[2])
        if c==b or c==s:
            return c>0 and may_touch(x[2],y[2]) and not forbidden(b+p if c==b else m-s+p)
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
        weights=[weight(v[2]) for v in W]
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
        enumerate_bad((1<<len(W))-1,(record(x),),weight(x[2]))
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
    def visit(i,prev,U,miss):
        counts[i]+=1
        if i==m:
            if len(miss)<2 or not can_add(prev,0):return
            add(prev,0)
            counts[12]+=1
            assert len(miss)>=9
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
    print('m=11 prefix counts, rim closures',counts[1:13])


if __name__=='__main__':
    span_caps()
    five_check()
    for a,b,cap in [(11,False,9),(43,True,11)]:
        angle_cases(a,b,cap)
        angle_cases(a,b,cap-1,True)
    eleven()
