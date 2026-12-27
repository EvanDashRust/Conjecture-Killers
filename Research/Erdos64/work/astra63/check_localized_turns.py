"""Localized series controls. Standard library only."""
from collections import Counter
from itertools import product

assert __debug__
stats=Counter()


def pow2(n):
    return n>0 and n&(n-1)==0


def spectra(n, bits):
    # Coefficients of J and its reciprocal. All computations here are binary.
    seq=[1]+list(bits)+[0]*n
    inv=[1]
    for j in range(1,n+2):
        inv.append(sum(seq[k]*inv[j-k] for k in range(1,j+1))%2)
    f=[0]+[sum(seq[k] for k in range((i+1)//2) if pow2(i-2*k))%2
           for i in range(1,n+1)]
    h=[0]
    for d in range(1,n+1):
        j=(d+1)//2
        coeff=inv[j]
        if d%2:
            coeff ^= sum(inv[j-k] for k in range(1,j+1) if pow2(k))%2
        h.append(coeff)
    return f,h


def host(pairs):
    E=pairs[:]
    vertices={v for e in E for v in e}
    k=max(vertices)+1
    for i in sorted(vertices):
        count=sum(i in e for e in E)
        if count==2:
            E.append((i,k))
            k+=1
        else:
            assert count in (1,3)
    return k,E


def paths(n,E):
    # Every ordered vertex list is simple. Circuits are recorded by
    # their edge sets once; paths are recorded from both ends.
    adj=[[] for _ in range(n)]
    for i,(x,y) in enumerate(E):
        adj[x].append((y,i))
        adj[y].append((x,i))
    all_p=[]
    circuits=set()
    for v in range(n):
        pending=[((v,),0,None)]
        while pending:
            p,mask,first=pending.pop()
            for y,j in adj[p[-1]]:
                if y not in p:
                    add=mask|1<<j
                    e=j if first is None else first
                    all_p.append((v,y,add,e))
                    pending.append((p+(y,),add,e))
                elif y==v and len(p)>2:
                    circuits.add(mask|1<<j)
    return all_p,circuits


def test(pairs):
    n,E=host(pairs)
    m=len(E)
    ps,cs=paths(n,E)
    assert not any(pow2(s.bit_count()) for s in cs)
    byedge=[[] for _ in E]
    for i,j,S,_ in ps:
        if i<j:
            for b in range(m):
                if S>>b&1:
                    byedge[b].append(S)
    F=(1<<m)-1
    odd=[0]*(F+1)
    for s in range(1,F+1):
        a=s&-s
        v,w=E[a.bit_length()-1]
        odd[s]=odd[s^a]^(1<<v)^(1<<w)
    for bits in product(range(2),repeat=4):
        f,h=spectra(n,bits)
        N=[1]+[0]*F
        for s in range(1,F+1):
            for p in byedge[(s&-s).bit_length()-1]:
                if (s&p)==p and not odd[p]&odd[s^p]:
                    N[s]^=N[s^p]*f[p.bit_count()]
        assert N[F]
        start=Counter()
        for x,y,p,e in ps:
            start[x,e,p.bit_count()] += N[F^p]*f[p.bit_count()]
            stats["marked paths"]+=1
            t=1
            for c in cs:
                if c&p==p:
                    t^=h[(c^p).bit_count()]
            assert N[F^p]==t
            if not any(bits) and p.bit_count()==1:
                assert N[F^p]
            if bits==(1,1,0,1) and p.bit_count()==2:
                assert N[F^p]
        for j,(x,y) in enumerate(E):
            for site in (x,y):
                total=0
                for k in range(1,n):
                    term=int(k==1)
                    for c in cs:
                        if c>>j&1:
                            d=c.bit_count()-k
                            term ^= int(d==0) if d<=0 else h[d]
                    assert start[site,j,k]%2==term*f[k]
                    total ^= term*f[k]
                    stats["directed length checks"]+=1
                target=1
                for c in cs:
                    if c>>j&1:
                        target ^= f[c.bit_count()+1]
                assert total==target
        if bits==(1,1,0,1):
            for x in range(n):
                star=sum(1<<j for j,e in enumerate(E) if x in e)
                if star.bit_count()==3:
                    assert N[F^star]
                    stats["star choices"]+=3


def control(p):
    # A base l-edge path is charged separately. In the remaining graph
    # keep the real branches of the prescribed two-terminal piece.
    E=[(0,1),(0,2),(1,2)]
    s,t,n=0,1,3
    while p>1:
        d=2 << int(s!=0)
        p//=2
        a,b=n,n+1
        n+=2
        for x,y,length in [(a,b,d),(a,s,d//2),(b,t,d//2)]:
            v=[x]+list(range(n,n+length-1))+[y]
            E.extend(zip(v,v[1:]))
            n+=length-1
        s,t=a,b
    ps,cs=paths(n,E)
    assert all(not pow2(q.bit_count()) for q in cs)
    return sorted(q.bit_count() for i,j,q,e in ps if i==s and j==t)


def marked_star(n,E,q):
    ps,cs=paths(n,E)
    assert not any(pow2(s.bit_count()) for s in cs)
    m=len(E)
    F=(1<<m)-1
    parity=[0]*(F+1)
    normal=[0]*(F+1)
    normal[0]=1
    allowed=[p for x,y,p,_ in ps if x<y and
             (p.bit_count()==1 or pow2(p.bit_count()-1))]
    for s in range(1,F+1):
        b=s&-s
        x,y=E[b.bit_length()-1]
        parity[s]=parity[s^b]^(1<<x)^(1<<y)
        normal[s]=sum(normal[s^p] for p in allowed if b&p and s&p==p
                      and not parity[p]&parity[s^p])%2
    for v in range(n):
        star=sum(1<<k for k,e in enumerate(E) if v in e)
        if star.bit_count()<3:continue
        if q is None:
            assert v==0 and normal[F^star]==1
            stats["higher stars"]+=1
            break
        if v==q or (min(v,q),max(v,q)) in E or (v,q) in E:continue
        arrivals=sum(pow2(s.bit_count()+1) for i,j,s,e in ps if i==q and j==v)
        assert normal[F^star]==(1+arrivals)%2
        stats["defect star probes"]+=1


def main():
    for n in (3,5,6):
        test([(j,(j+1)%n) for j in range(n)])
    test([(0,1),(0,2),(0,3),(1,4),(1,5),(3,6),(3,7)])
    test([(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,2)])
    for n in (5,6,7):
        marked_star(2*n-1, [(i,(i+1)%n) for i in range(n)]+
                    [(i,i+n-1) for i in range(1,n)],0)
    for k in (4,5):
        marked_star(k+5,[(0,x) for x in range(1,k+1)]+[(1,2),(3,4)]+
                    [(x,x+k) for x in range(1,5)],None)
    choices={p:control(p) for p in (1,2,4)}
    assert choices=={1:[1,2],2:[2,3,4],4:[4,6,7,8]}
    for l in range(3,2049):
        p=2 if pow2(l+1) else 4 if pow2(l+2) else 1
        assert not any(pow2(l+d) for d in choices[p])
    for bits in product(range(2),repeat=4):
        f,h=spectra(12,bits)
        for entries in choices.values():
            assert sum(h[d] for d in entries)%2==1
    print("Simultaneous controls",choices,"through prescribed length",l)
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
