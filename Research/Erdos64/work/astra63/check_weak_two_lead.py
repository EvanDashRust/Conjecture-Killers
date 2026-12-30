"""Finite reduced checks for the D,W,E exclusions and two-lead payment."""
from itertools import product
from random import Random
D,W,E=range(3)


def compatible(a,b,d):
    if a==b==E and d<=3:
        return False
    if {a,b}=={D,E} and d<=2:
        return False
    if a==b==D and d in (2,6):
        return False
    if a==b==W and d==1:
        return False
    return True


def three_tests():
    for a,b,c in product(range(3),repeat=3):
        if E not in (a,b,c):
            continue
        if all(compatible(x,y,2) for x,y in ((a,b),(a,c),(b,c))):
            assert sorted((a,b,c))==[W,W,E]
            for i,j in product((0,1),repeat=2):
                lengths=[3,1+i,1+j]
                assert sum(max(0,t-2) for t in lengths)==1
        if compatible(a,b,1) and compatible(b,c,1) and compatible(a,c,2):
            assert (a,b,c)==(W,E,W)
            for i,j in product((0,1),repeat=2):
                assert max(1+i,2,1+j)==2


def meeting(a,b,c,d):
    # Common ends of (a,b),(c,d). Positions a,c near the common end.
    labels=[a,b,c,d]
    coordinates=[-1,-2,1,2]
    if any(not compatible(x,y,abs(i-j)) for x,i in zip(labels,coordinates)
           for y,j in zip(labels,coordinates) if i<j):
        return False
    if E not in labels:  # original W,D common-end constraint
        return False
    if a==E:
        assert b==c==W   # added E-centered theta
        return False
    if c==E:
        assert d==a==W
        return False
    return True


def local_tests():
    three_tests()
    admitted=[w for w in product(range(3),repeat=4) if meeting(*w)]
    assert admitted and all(a!=E and c!=E for a,b,c,d in admitted)
    print('survivors of partial tests at one shared end',len(admitted))
    print('survivors of both-end meeting test',
          sum(meeting(b,a,d,c) for a,b,c,d in admitted))
    assert not any(meeting(b,a,d,c) for a,b,c,d in admitted)
    for n in (3,4):
        count=0
        for row in product(range(3), repeat=2*n):
            count+=1
            assert not all(meeting(row[2*i-1],row[2*i-2],row[2*i],row[2*i+1])
                           for i in range(n))
        print('cycle link assignments',n,count)
    seen=0
    for i,j,b,c in product(range(3),repeat=4):
        if not compatible(i,j,1) or not compatible(i,j,6):
            continue
        if not compatible(i,b,2) or not compatible(j,c,2):
            continue
        if j==E or (E not in (i,j) and j==D):
            i,j,b,c=j,i,c,b
        assert i in (D,E) and j==b==W
        seen+=1
    print('terminal-band patterns reaching one of the theta tests',seen)


def ladder_tests():
    seen=0
    for g,w in ((4,2),(6,3),(3,3)):
        for bands in range(1,8):
            for row in product((1,2,3), repeat=4+bands-1):
                a,b,c,d,*seams=row
                if (a-b-w)%g or (c-d-w)%g:
                    continue
                seen+=1
                if a+b+c+d+2*sum(seams) in (4,8):
                    continue
                if any(2*w+2*s in (4,8) for s in seams):
                    continue
                if seams and any(x>1 and seams[0]>1 for x in (a,b)):
                    continue
                if seams and any(x>1 and seams[-1]>1 for x in (c,d)):
                    continue
                if any(s>1 and t>1 for s,t in zip(seams,seams[1:])):
                    continue
                if any(s==w==3 for s in seams):
                    continue  # 4-cycle of length-three links
                if seams and a+b+2*seams[0]+w in (4,8):
                    continue
                if bands==1 and ((a>1 and c>1) or (b>1 and d>1)):
                    continue
                assert (bands,g,w)==(1,3,3) and sorted([a,b,c,d])==[1,1,2,2]
    print('weighted ladders satisfying the end tests',seen)


def interval_tests():
    def hits(lo,hi):
        return (1<<max(2,(lo-1).bit_length()))<=hi
    checked=0
    for a in range(3,100):
        assert all(hits(a+1+d,2*a+2+d) for d in (1,2))
        for b in range(3,100):
            assert all(hits(a+b+d,2*(a+b)+2+d) for d in (1,2,3))
            checked+=1
    print('interval pairs',checked)


def redistribution():
    rng=Random(63601)
    checked=0
    for _ in range(3000):
        n=rng.randrange(1,50)
        orders=[rng.randint(3,100) for _ in range(n)]
        joins=[rng.randrange(2) for _ in range(n+1)]
        t=sum(joins)
        new=[int(t>=n)]+[int(j<t) for j in range(n-1)]+[int(t>n)]
        assert sum(new)==t
        before=sum(orders)-joins[1:n].count(0)+joins[0]+joins[n]
        after=sum(orders)-new[1:n].count(0)+new[0]+new[n]
        assert before==after
        assert 3*n-t>=1
        checked+=1
    print('lead redistributions',checked)


if __name__=='__main__':
    local_tests()
    ladder_tests()
    interval_tests()
    redistribution()
