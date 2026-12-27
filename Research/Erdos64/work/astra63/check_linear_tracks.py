"""Check the sampling invariants independently of the graph input.
The diagrams are abstract track families, not counterexamples.
"""
from random import Random
from itertools import combinations, combinations_with_replacement
from collections import defaultdict,Counter


def price_tests():
    base=((2,5,6),(3,4,5,6),(4,5),(3,4,5))
    n=0
    for a in range(3,13):
        for k in range(2,11):
            for marks in combinations_with_replacement(range(4),k):
                totals={0}
                for m in (0,)*a+marks:
                    totals={x+y for x in totals for y in base[m]}
                lo,hi=min(totals),max(totals)
                assert hi+3*k>=2*(lo+a)
                assert all(x in totals for x in range(lo+6,hi+1))
                if hi>=2*lo+10:
                    assert any(x>=4 and x&(x-1)==0 for x in totals)
                n+=1
    print("Exact marked menu tests",n)


def track_test(rows,pos,mates,sample):
    q=len(sample)
    full=[t for t,ends in enumerate(mates) if set(ends)<=sample]
    marks=set(full)
    links=[]
    for i in sample:
        prev=None
        inside=[]
        for x in rows[i]:
            if x in marks:
                if prev is not None:
                    links.append((prev,x,inside))
                inside=[]
                prev=x
            else:
                inside.append(x)
    footprint=set(marks)
    for a,b,inside in links:
        assert a!=b and not footprint.intersection(inside)
        footprint.update(inside)
    assert len(links)<=2*len(marks)
    def bridge(j):
        x,y,_=links[j]
        seen={x}
        while True:
            old=len(seen)
            for k,(a,b,_) in enumerate(links):
                if j!=k and (a in seen or b in seen):
                    seen.update((a,b))
            if len(seen)==old:return y not in seen
    b=sum(map(bridge,range(len(links))))
    assert b<=q
    return b,len(links)


def charges(rows,pos,mates,k,L):
    total=good=short=far=0
    marks=[]
    for i,r in enumerate(rows):
        a=[j for j,x in enumerate(r) if pos[x]==i]
        total+=len(a)
        for t,j in enumerate(a):
            if min(t,len(a)-1-t)<k:
                short+=1
                continue
            if max(j-a[t-k],a[t+k]-j)>L:
                far+=1
                continue
            good+=1
            other=set(mates[r[j]])-{i}
            assert len(other)==1
            for lo,hi in ((j+1,a[t+k]+1),(a[t-k],j)):
                avoid=set().union(*(set(mates[x]) for x in r[lo:hi]))-{i}
                if other.isdisjoint(avoid):
                    assert len(avoid)<=L
                    marks.append((i,j,lo,hi,avoid))
                    break
            else:
                raise AssertionError("no usable direction")
    assert total==len(mates)==good+short+far
    assert short<=2*k*len(rows) and L*far<=4*k*total
    return marks


def run():
    rng=Random(646071)
    count=edges=bridges=0
    for _ in range(56):
        p=rng.randrange(2,9)
        paths=[[] for i in range(p)]
        pos=[]
        mates=[]
        for i,j in combinations(range(p),2):
            for t in range(rng.randrange(3)):
                paths[i].append(len(mates))
                paths[j].append(len(mates))
                mates.append((i,j))
                pos.append(rng.choice((i,j)))
        for row in paths:rng.shuffle(row)
        for m in range(1<<p):
            b,e=track_test(paths,pos,mates,{i for i in range(p) if m>>i&1})
            count+=1
            edges+=e
            bridges+=b
    print("All samples of 56 diagrams",count,"intervals",edges,"bridges",bridges)
    p=451
    rows=[[] for i in range(p)]
    pos=[]
    mates=[]
    for i,j in combinations(range(p),2):
        for t in range(2):
            rows[i].append(len(mates))
            rows[j].append(len(mates))
            pos.append((i,j)[t])
            mates.append((i,j))
    for r in rows:rng.shuffle(r)
    marks=charges(rows,pos,mates,64,1024)
    print("Two contacts per track pair",len(mates),"eligible",len(marks))
    assert len(marks)==p*(p-1-128)
    # Condition on both tracks at one marker to test its actual interval.
    for i,j,lo,hi,avoid in rng.sample(marks,400):
        sample=set(mates[rows[i][j]])
        sample.update(h for h in range(p) if h not in avoid and rng.randrange(8)==0)
        span=rows[i][lo:hi]
        assert all(not set(mates[x])<=sample for x in span)
        assert sum(pos[x]==i for x in span)==64
    print("Conditional interval checks 400")


if __name__=="__main__":
    price_tests()
    run()
