"""Finite local arithmetic controls for spare_marked_pair.md and the edge-label quota."""
from itertools import product

def first_band(gmax=64):
    count=hit=0
    for g in range(3,gmax+1):
        for a,b,c,d in product((1,2),repeat=4):
            if a+b==4 or c+d==4: continue
            for h in range(g):
                count+=1
                if len({v%g for v in [a+c,b+d,a+h+d,b+h+c]})!=1:continue
                hit+=1
                assert a==b==c==d==1
    print('first opening at marked poles, tested, forced square',count,hit)

def single_band(gmax=64):
    count=hit=0
    for g in range(3,gmax+1):
        # one exterior exception. All possible positions covered by K4 symmetry.
        for h in range(g):
            for rung in [2,3]:
                count+=1
                if not all((v+1)%g==0 for v in [2,h+1,2+rung,h+rung+1]):continue
                hit+=1
                assert rung==3 and 2+rung+3==8
    # a nonempty tree formed by a matching plus one edge has two leaves
    for k in [2,3,4]:
        adj=[set() for _ in range(k)]
        for i in range(1,k):
            adj[i-1].add(i);adj[i].add(i-1)
        leaves=[i for i in range(k) if len(adj[i])==1]
        assert len(leaves)==2
    print('one band at lead neighbors, exterior hole tests, resulting octagons',count,hit)

def many_bands(gmax=64):
    checks=0
    for g in range(3,gmax+1):
        for b in range(2,12):
            # exception placement i is point 2i+1 for band i and 2i for a joining cut
            for loc in range(2*b+1):
                clean=[i for i in range(b) if 2*i+1!=loc]
                usable=[i for i,lead in [(0,0),(b-1,2*b)] if i in clean and loc!=lead]
                assert usable
                for r in (2,3):
                    checks+=1
                    if r%g:continue # the polar comparison beside a clean rung
                    assert r==g==3
                    assert [v for v in [2,3] if not (2*v)%g]==[3]
                    if any(i in clean and i+1 in clean and 2*i+2!=loc for i in range(b-1)):
                        assert 2*r+2==8
                    else:
                        assert b<=3 and (b+2)%g!=0
    print('multiband positional and residue tests',checks)

def square_mask(a):
    new=0
    while a:
        k=(a&-a).bit_length()-1
        new|=1<<(2*k);a&=a-1
    return new

def deg_polynomial(c,j):
    c&=(1<<j)-1
    assert c&1
    # c is low j coefficients in u. Force sum of coefficients zero.
    c|=(c.bit_count()&1)<<j
    assert c.bit_count()%2==0
    return c.bit_length()-1,c

def label_rules():
    tests=weights=0
    for j in range(3,18):
        D=1<<(j-1).bit_length()
        for x in range(D):
            # t^x=(1+u)^x; positive lifted exponent is x or D
            a=sum(1<<v for v in range(x+1) if not v&~x)
            d,c=deg_polynomial(a,j)
            p=x or D
            if p<=j: assert d==p
            if 2*d>=j:assert 2*p>=j
            weights+=1
        for a in range(1,1<<j,2):
            d,c=deg_polynomial(a,j)
            e,b=deg_polynomial(square_mask(a),2*j)
            assert b==square_mask(c) and e==2*d
            tests+=1
    print('binary series doubling and residues',tests,weights)

if __name__=='__main__':
    first_band()
    single_band()
    many_bands()
    label_rules()
