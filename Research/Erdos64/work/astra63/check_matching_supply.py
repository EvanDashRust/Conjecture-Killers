"""Finite local controls for matching_supply.md. Run with assertions enabled."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, permutations
from check_six_types import DATA
from check_turn_payments import costs, pairings, make
from check_tt_angles import plus

cells = dict(DATA,T=('01 12 20','012'))


def visit_checks():
    count = Counter()
    models = [
        ('P','01 02','01234','01122','0'),
        ('P','01','1234','0011',''),
    ]
    for a in combinations('01234',3):
        models.append(('P','01 12 20',''.join(a),'012',''))
    for free in ('23','34'):
        models.append(('R2','01 12 20','2345','0112',free))
    for piece,e,z,m,free in models:
        drawing = make(cells[piece][0])
        proxy = make(e)
        assert all(len(proxy[a])+m.count(a)>=3 for a in proxy)
        for size in [2,4]:
            for s in combinations(range(len(z)),size):
                c = sum(z[i] not in free for i in s)
                used = ''.join(z[i] for i in s)
                for pairs in pairings(s):
                    physical = costs(drawing,z,pairs)
                    for q in costs(proxy,m,pairs):
                        count[piece,size]+=1
                        d = sorted(p-2*q for p in physical)
                        assert d[0] <= 0 and d[-1]>=-c
                        assert all(b-a<=3 for a,b in zip(d,d[1:]))
                        if c>=2:continue
                        if piece=='P':
                            assert c==1 and q==2 and size==2
                        if q==1:
                            assert piece=='R2' and used=='34' and 0 in d
                        elif 0 in d:
                            assert set(d)&{-1,1}
                        elif -1 in d:
                            assert c==1 and piece=='R2' and q==3 and used in ('24','35')
                        else:
                            assert c==1 and q==2 and {-2,1}<=set(d)
                            assert (piece=='P' and used in ('01','04')) or (
                                piece=='R2' and used=='45' and free=='34')
    print('tests by piece and visits',count)


def double_checks():
    physical = {}
    for p,(e,z) in cells.items():
        for a,b in combinations(z,2):
            physical[p,a+b]=costs(make(e),a+b,[(0,1)])
    count=Counter()
    A={('X','34'),('X','56'),('R6','67'),('R2','34')}
    D={('X','36'),('X','45'),('R6','24')}
    for u,v in combinations_with_replacement(physical,2):
        if plus(physical[u],physical[v])&{4,8,16}:continue
        p,a=u
        l,b=v
        if 'T' in (p,l):
            if p=='T':p,l,a,b=l,p,b,a
            assert p=='P' and physical[p,a]=={3,4}
            count['TP']+=1
            continue
        assert not {p,l}&{'R4','R5'}
        if 'P' in (p,l):continue
        if any(kind=='R2' and sites not in ('23','34') for kind,sites in (u,v)):continue
        assert (u in A and v in D) or (u in D and v in A)
        count['AD']+=1
    for a,b in permutations('34'):
        E=cells['R6'][0]+' '+cells['R2'][0].translate(str.maketrans('012345','abcdef'))
        E+=' 2'+chr(97+int(a))+' 4'+chr(97+int(b))
        for i,j in product('67','cf'):
            prices=costs(make(E),i+j,[(0,1)])
            assert set(range(7,15))<=prices
            count['R6 link R2']+=1
    print('double tests',count)
    return physical


def check_sums(physical):
    group=[{-1,1,2},{-2,-1,1},{-2,1,2,3}]
    for n in range(4):
        for ls in product(group,repeat=n):
            z={0,1}
            for s in ls:z=plus(s,z)
            assert 0 in plus(z,{-1})
            r=plus(z,{-2,1})
            if not n:
                assert all(0 in plus(r,q) for q in [{0,1},{0,-1},{0,2}])
            else:assert 0 in r
    for p,(edges,z) in cells.items():
        if p in ('R4','R5'):
            for ab in combinations(z,2):
                for q in (2,3):
                    s={x-2*q for x in physical[p,''.join(ab)]}
                    assert {0,1}<=s and {-1,2}&s
    A={2,5,6}
    prices=A
    tested=0
    for r in range(2,18):
        prices=plus(prices,A)
        for (key,ab),s in list(physical.items())+[(('TG',''),plus({2,3},{2,5}))]:
            if key=='P':continue
            vals=plus(prices,s)
            if key=='T' and r==2:
                assert 16 in plus(plus(s,A),physical['R6','67'])
            else:assert any(x&(x-1)==0 for x in vals)
            if r>=7:
                l,h=2*r+6+min(s),6*r+max(s)
                assert h>=2*l-2 and set(range(l,h+1))<=vals,(r,key,ab,l,h)
            tested+=1
    print('pivot tests',tested)
    print('short charged packets checked')


def deletion_checks():
    # At any A corner, each seam is absent, faces T, or is a
    # single nonsupplier seam that can (H) or cannot (Z) act as source.
    n=0
    for s,t in product('0THZ',repeat=2):
        for r2source in (False,True):
            # Port 4 in R2 is the second port here.
            d0=int(s=='H' and t=='T')
            d1=int((t=='H' and s=='T') or (r2source and t in 'HZ'))
            assert d0+d1<=1
            assert 2+int(s!='0')+int(t!='0')-d0-d1>=3-int(s=='0')-int(t=='0')
            n+=1
    print('single A corner budgets',n)


if __name__=='__main__':
    visit_checks()
    check_sums(double_checks())
    deletion_checks()
