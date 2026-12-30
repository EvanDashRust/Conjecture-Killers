"""Independent selection checks for linear_word.md, using integer bit masks."""
from itertools import combinations_with_replacement, product
from random import Random
from check_even_word import connected


def rank(vs):
    pivots={}
    for v in vs:
        while v:
            i=v.bit_length()
            if i in pivots:
                v ^= pivots[i]
            else:
                pivots[i]=v
                break
    return len(pivots)


def test(n,fixed,slots,m,pairs,targets):
    # Each slot contains (batch bit index, tuple of names).
    g=len(fixed)
    assert set(fixed)==set(range(n))
    initial=[(1<<a)^(1<<fixed[(i+1)%g]) for i,a in enumerate(fixed)]
    tree=[]
    for i,v in enumerate(initial):
        if rank([initial[j] for j in tree]+[v])>len(tree):tree.append(i)
    assert len(tree)==n-1
    matrix=[0]*(n+g)
    for i,lst in enumerate(slots):
        for j,A in lst:
            for a in A:
                matrix[a]^=1<<j
                matrix[n+i]^=1<<j
    r=rank(matrix)
    assert r<=(n-1 if pairs else g+n-1)
    ok=[]
    split=0
    for mask in range(1<<m):
        if any((v&mask).bit_count()%2 for v in matrix):continue
        E=[];rows=[];degrees=[0]*n
        for i,lst in enumerate(slots):
            seq=[fixed[i]]
            row=initial[i]
            for j,A in lst:
                if mask>>j&1:
                    seq.extend(A)
                    for a in A:row^=1<<a
            seq.append(fixed[(i+1)%g])
            assert len(seq)%2==0
            new=0
            for a,b in zip(seq[::2],seq[1::2]):
                E.append((a,b))
                degrees[a]+=1;degrees[b]+=1
                new^=(1<<a)^(1<<b)
            assert new==row
            if i in tree:rows.append(row)
        assert not any(d%2 for d in degrees)
        conn=connected(set(fixed),E)
        if rank(rows)==n-1:
            assert conn
            ok.append(mask)
        if not conn:split+=1
    worst=max(min((a^b).bit_count() for b in ok) for a in targets)
    assert worst<=n-1+r
    return split,worst


def small():
    total=bad=0
    for n in (1,2,3):
        f=list(range(n))
        for pairs in (True,False):
            for m in range(4):
                for gaps in combinations_with_replacement(f,m):
                    for v in product(range(n),repeat=m*(1+pairs)):
                        st=[[] for i in f]
                        for j,i in enumerate(gaps):
                            st[i].append((j,v[2*j:2*j+2] if pairs else (v[j],)))
                        s,_=test(n,f,st,m,pairs,range(1<<m))
                        bad+=s
                        total+=1
    print('small words',total,'disconnected even selections',bad)


def random_tests():
    rng=Random(640852)
    for pairs in (True,False):
        bad=0
        for _ in range(350):
            n=rng.randint(1,8)
            f=list(range(n))*2
            rng.shuffle(f)
            st=[[] for i in f]
            m=rng.randint(3,12)
            for j in range(m):
                for i in range(rng.choice((1,1,1,2,3))):
                    A=tuple(rng.randrange(n) for _ in range(1+pairs))
                    rng.choice(st).append((j,A))
            full=(1<<m)-1
            s,_=test(n,f,st,m,pairs,[full]+[rng.randrange(1<<m) for j in range(10)])
            bad+=s
        print('random batch tests',350,'pairs',pairs,'disconnected even selections',bad)
def sharp():
    for n in range(2,10):
        f=[s for i in range(1,n) for s in (0,i)]
        m=len(f)
        st=[[(i,(f[i],f[(i+1)%m]))] for i in range(m)]
        split,worst=test(n,f,st,m,True,[(1<<m)-1])
        assert split==(1<<(n-1))-1 and worst==2*n-2
    print('sharp losses at 2 through 9 names')


if __name__=='__main__':
    small()
    random_tests()
    sharp()
