"""Small, standard-library checks for matching_transfer.md."""
from collections import Counter
from functools import lru_cache
from itertools import combinations


def bits(x):
    while x:
        yield (x&-x).bit_length()-1
        x &= x-1


def parity(x):
    return x.bit_count()&1


def rank(rows):
    pivots={}
    for row in rows:
        while row:
            p=row.bit_length()
            if p not in pivots:
                pivots[p]=row
                break
            row ^= pivots[p]
    return len(pivots)


def cycle_basis(G):
    # Eliminate columns of the binary incidence matrix by their leading rows.
    seen={}
    C=[]
    for i,(u,v) in enumerate(G):
        x=(1<<u)|(1<<v)
        y=1<<i
        while x:
            t=x.bit_length()
            if t not in seen:
                seen[t]=(x,y)
                break
            a,b=seen[t]
            x^=a
            y^=b
        if not x:
            C.append(y)
    return C


def even_basis(C):
    V=[]
    odd=0
    for x in C:
        if not parity(x):
            V.append(x)
        elif odd:
            V.append(x^odd)
        else:
            odd=x
    return V


def all_words(V,a=0):
    W=[a]
    for x in V:
        W += [x^y for y in W]
    return W


def gram(V):
    return [sum(parity(x&y)<<i for i,y in enumerate(V)) for x in V]


def incidence(G):
    return [sum(1<<i for i,e in enumerate(G) if a in e or b in e) for a,b in G]


def matchings(bad,U,k):
    if not k:
        yield 0
        return
    while U.bit_count()>=k:
        j=next(bits(U))
        U ^= 1<<j
        for m in matchings(bad,U & ~bad[j],k-1):
            yield m | (1<<j)


def gamma(V,I):
    # Impose the coordinate conditions one by one, explicitly keeping
    # a basis of the common kernel. A rank loss returns a zero term.
    Z=V[:]
    for i in bits(I):
        j=next((j for j,x in enumerate(Z) if x>>i&1),None)
        if j is None:
            return 0
        a=Z.pop(j)
        Z=[x^a if x>>i&1 else x for x in Z]
    return int(rank(gram(Z))==len(Z))


def components(bad,x):
    C=[]
    while x:
        y=x&-x
        while True:
            old=y
            for j in bits(old):
                y |= bad[j]&x
            if old==y:
                break
        C.append(y)
        x ^= y
    return C


def prism(i):
    return [(i+k,i+(k+1)%3) for k in range(3)]+[
        (i+3+k,i+3+(k+1)%3) for k in range(3)]+[(i+k,i+3+k) for k in range(3)]


def control():
    G=[(i,j) for i in range(3) for j in (3,4,5) if (i,j)!=(0,3)]
    G += [(0,6),(3,6)]+[x for x in prism(7) if x!=(7,10)]+[(7,13),(10,13)]
    G += [x for x in prism(14) if x!=(14,15)]+[(6,14),(13,15)]
    return sorted(tuple(sorted(e)) for e in G)


def marked(G,x):
    return [G[i] for i in bits(x)]


def verifier(G,exponents):
    C=cycle_basis(G)
    V=even_basis(C)
    W=all_words(C)
    bad=incidence(G)
    E=(1<<len(G))-1
    powers=[1<<i for i in range(exponents)]

    @lru_cache(None)
    def matchpoly(x):
        # Matchings by direct inclusion-exclusion on a physical edge.
        if not x:
            return 1
        e=next(bits(x))
        return matchpoly(x^(1<<e)) ^ (matchpoly(x&~bad[e]) << 1)

    @lru_cache(None)
    def inverse(B):
        assert B&1
        q=1
        acc=B
        for i in range(1,powers[-1]+1):
            if acc>>i&1:
                q |= 1<<i
                acc ^= B<<i
        return q

    checks=0
    witnesses=Counter()
    for x in W:
        B=matchpoly(x)
        Q=inverse(B)
        D=components(bad,x)
        subs=all_words(D)
        assert sorted(subs)==sorted(y for y in W if not (y&~x))
        h=x.bit_count()
        if h in [8,16]:
            witnesses[h]+=1
        for k in powers:
            if h%(2*k)==0:
                assert (B>>k)&1 == sum(y.bit_count()==k for y in subs)%2
        for e in bits(x):
            R=matchpoly(x&~bad[e])<<1
            length=next(y.bit_count() for y in D if y>>e&1)
            normalized=0
            for j in bits(R):
                normalized ^= Q << j
            for k in powers:
                assert ((normalized>>k)&1)^1 == (k%length==0)
                if h%(2*k)==0:
                    expected=sum(y.bit_count()<k or
                               (y.bit_count()==k and y>>e&1) for y in subs)&1
                    assert (R>>k)&1 == expected
                if h==2*k:
                    assert (R>>k)&1 == (len(D)==1)
                checks+=1
    print('rank, even dimension, alternating rank',len(C),len(V),rank(gram(V)),
          'marked checks',checks,'windows',dict(sorted(witnesses.items())))

    # Verify the determinant sum in (8) when the input is the 20-site graph.
    if len(G)==30:
        assert len(C)==11 and len(V)==10 and rank(gram(V))==10
        assert witnesses==Counter({8:39,16:294})
        left=right=lower=upper=0
        for M in matchings(bad,E,4):
            if gamma(V,M):
                left ^= M
        for U in W:
            if U.bit_count()==4:
                if gamma(V,U):
                    right ^= U
            if U.bit_count()==3:
                for j in bits(E^U):
                    if gamma(V,U|(1<<j)):
                        right ^= 1<<j
            if U.bit_count() in (8,16):
                assert len(components(bad,U))>1
                for j in bits(U):
                    z=(matchpoly(U&~bad[j])>>3)&1
                    if U.bit_count()==8:
                        lower ^= z<<j
                    else:
                        upper ^= z<<j
        expected=[(7,8),(7,9),(8,9),(10,11),(10,12),(11,12)]
        assert left==right==upper and lower==0 and marked(G,left)==expected
        print('marked determinant and upper-size masks',marked(G,left),marked(G,upper))


def local_ranks():
    # Unique-completion and width tests for affine families in (3),(4),(10).
    cases=0
    equalities=0
    nonzero=0
    for G in [prism(0),[(i,j) for i in range(3) for j in (3,4,5)],
              list(combinations(range(4),2)),[(0,1),(1,2),(2,3),(3,0)]]:
        E=(1<<len(G))-1
        bad=incidence(G)
        C=cycle_basis(G)
        for j in range(len(C)+1):
            for V in combinations(C,j):
                other=[x for x in C if x not in V]
                for a in all_words(other):
                    W=all_words(V,a)
                    w=max(map(int.bit_count,W))
                    for p in (2,3):
                        if w<2*p:continue
                        cases+=1
                        expected=0
                        for x in W:
                            if x.bit_count()==2*p and len(components(bad,x))==1:
                                expected ^= x
                        answer=0
                        det=0
                        for M in matchings(bad,E,p):
                            vertices={a for i in bits(M) for a in G[i]}
                            forbidden=sum(1<<i for i,(u,v) in enumerate(G)
                                          if u not in vertices or v not in vertices)
                            allowed=[x for x in W if not forbidden&x and not M&~x]
                            if len(allowed)==1:answer ^= M
                            if j==w-p and gamma(list(V),M):det ^= M
                        assert expected==answer
                        if j>w-p:assert not answer
                        if j==w-p:
                            equalities+=1
                            assert expected==det
                            nonzero+=bool(det)
    print('affine completion tests, degree equalities, nonzero',cases,equalities,nonzero)


def four_paths():
    lengths=[1,2,4,5]
    G=[]
    n=2
    for k in lengths:
        p=[0]+list(range(n,n+k-1))+[1]
        G.extend(zip(p,p[1:]))
        n+=k-1
    bad=incidence(G)
    E=(1<<len(G))-1
    @lru_cache(None)
    def poly(x):
        if not x:return 1
        i=next(bits(x))
        return poly(x^(1<<i)) ^ (poly(x & ~bad[i]) << 1)
    inverse=1
    acc=poly(E)
    for j in range(1,17):
        if acc>>j&1:
            inverse ^= 1<<j
            acc ^= poly(E)<<j
    false=0
    for i,(a,b) in enumerate(G):
        R=0
        for j in bits(poly(E & ~bad[i]) << 1):
            R ^= inverse<<j
        active=1<<a
        for k in range(2,17):
            new=0
            for x,y in G:
                if active>>x&1:new^=1<<y
                if active>>y&1:new^=1<<x
            active=new
            assert ((active>>b)&1)==((R>>k)&1)
        false |= (1^((R>>8)&1))<<i
    assert list(bits(false))==[1,2,3,4,5,6]
    print('four paths, false marks at eight',false.bit_count())


def prism_obstruction():
    G=prism(0)
    bad=incidence(G)
    W=all_words(cycle_basis(G))
    V=[x for x in W if not parity(x&7)]
    assert len(V)==8 and rank(V)==3
    assert all(len(components(bad,x))==1 for x in V if x)
    assert sorted(x.bit_count() for x in V)==[0,3,5,5,5,6,6,6]
    numbers=[]
    for k in range(4):
        count=Counter()
        for M in matchings(bad,(1<<len(G))-1,k):
            n=sum(not (M&~x) for x in V)
            assert n%2==0
            count[n]+=1
        numbers.append(dict(sorted(count.items())))
    print('prism, number of monomials by count on the subspace',numbers)


def cap_checks():
    # An unrestricted-degree test. All powers in each selected
    # window are checked by direct matching enumeration.
    hist=Counter()
    for n in range(3,7):
        E=list(combinations(range(n),2))
        G=E
        bad=incidence(G)
        C=cycle_basis(G)
        W=all_words(C)
        for x in W:
            k=x.bit_count()//2
            if x==0 or x.bit_count()!=2*k:
                continue
            A=0
            for M in matchings(bad,x,k):A ^= M
            connected=len(components(bad,x))==1
            regular=all(sum(i in G[j] for j in bits(x)) in (0,2) for i in range(n))
            assert A==(x if connected and regular else 0)
            hist[connected,regular]+=1
    print('arbitrary degree (connected, 2-regular off isolates)',dict(sorted(hist.items())))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verifier(control(),5)
    verifier(prism(0),5)
    verifier([(i,j) for i in range(3) for j in (3,4,5)],5)
    cap_checks()
    four_paths()
    local_ranks()
    prism_obstruction()
