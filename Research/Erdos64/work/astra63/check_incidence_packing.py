"""Finite incidence-packing checks for Erdős 64. No asymptotic assumptions."""
from itertools import combinations, product
from math import comb, prod
from sys import version_info


def local(d):
    if d<=3:
        return [[s for s in range(1<<d) if s.bit_count()%2==par] for par in [0,1]]
    return [[1<<i for i in range(d)],
            [0]+[(1<<i)|(1<<j) for i,j in combinations(range(d),2)]]


def one_row():
    tests=0
    for d in range(1,24):
        choices=local(d)
        assert tuple(map(len,choices))==((1<<(d-1),)*2 if d<=3 else (d,1+comb(d,2)))
        for x,y in product(range(2),repeat=2):
            for a,b in product(choices[x],choices[y]):
                w=(a^b).bit_count()
                assert (w if w<2 else w-2)<=x+y
                assert (w+x+y)%2==0
                tests+=1
    print("row distances",tests)


def tags(rows,n):
    # Give each incidence of a column the next available nonzero integer.
    degree=[0]*n
    for line in rows:
        for j in line:
            degree[j]+=1
    assert min(degree)>0
    offsets=[]; unused=[]; shift=0
    for d in degree:
        offsets.append(shift)
        K=1<<d.bit_length()
        unused.extend(t<<shift for t in range(d+1,K))
        shift+=d.bit_length()
    counters=[0]*n
    baseline=[0]
    exception=[]
    for line in rows:
        labels=[]
        for j in line:
            counters[j]+=1
            labels.append(counters[j]<<offsets[j])
        def code(w):
            ans=0
            for i,a in enumerate(labels):
                if w>>i&1:
                    ans^=a
            return ans
        a,b=map(lambda l:list(map(code,l)),local(len(line)))
        exception=([x^y for x,y in product(exception,a)] +
                   [x^y for x,y in product(baseline,b)])
        baseline=[x^y for x,y in product(baseline,a)]
    outputs=baseline+exception+[x^y for x,y in product(baseline,unused)]
    assert len(set(outputs))==len(outputs)
    assert max(outputs)<(1<<shift)
    counts=[tuple(map(len,local(len(r)))) for r in rows]
    base=prod(u for u,v in counts)
    assert len(outputs)==base*(1+len(unused))+sum((base//u)*v for u,v in counts)
    if max(degree)<=3 and max(map(len,rows))<=3:
        assert (1<<shift)==base*(1<<(len(rows)-degree.count(3)))
        assert len(outputs)==base*(1+len(rows)+degree.count(2))
    return len(outputs)


def tiny():
    tests=words=large=0
    # Enumerate every no-isolate, C4-free labelled intersection array up
    # to 4 by 4. With at most four rows, no nonempty projected graph
    # could have deficit <=2 (a simple graph would need >=5 edges).
    for n in range(1,5):
        choices=[c for r in range(1,n+1) for c in combinations(range(n),r)]
        for m in range(1,5):
            for rows in product(choices,repeat=m):
                if len(set().union(*rows))!=n:continue
                if any(len(set(a)&set(b))>=2 for a,b in combinations(rows,2)):continue
                words+=tags(rows,n)
                tests+=1
                large+=int(any(len(row)>3 for row in rows)
                           or any(sum(i in r for r in rows)>3 for i in range(n)))
    print("small arrays",tests,"including degree four",large,"literal outputs",words)
    trees=0
    for d in range(4,19):
        trees+=tags([tuple(range(d))],d)
        trees+=tags([(0,)]*d,1)
    print("star outputs",trees)


def cuts():
    cases=restrictions=0
    for b in range(24):
        for delta in range((b+1)//3+1):
            for leaves in range((b+1-3*delta)//2+1):
                q=delta+leaves
                cap=2**(b+1-q)-b-2+2*q
                assert 2*cap<=2**(b+2)-2*b-4
                if b==4 and cap>12:
                    assert delta==leaves==0
                for half in {cap-1,cap,cap+1,cap+2}:
                    u,v=half-delta,half+delta
                    two=b+1-3*delta-2*leaves
                    three=u-two-leaves
                    assert v-three==b+1-q
                    assert (1+v+two<=2**(v-three))==(half<=cap)
                    cases+=1
    for m in range(24,400):
        for u in range(1,m):
            v=m-u
            if abs(u-v)>3:continue
            assert comb(u-1,2)>3*v
            restrictions+=1
    print("subcubic cut inequalities",cases,"two-free counts",restrictions)


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    one_row()
    tiny()
    cuts()
    print("PASS. Finite controls only.")
