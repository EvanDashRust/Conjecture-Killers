"""Finite controls for the extra price test in uncapped_logical.md."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def reach(adj,start,ban=None):
    todo=[start]
    seen={start}
    while todo:
        x=todo.pop()
        for y in adj[x]:
            if y!=ban and y not in seen:
                todo.append(y)
                seen.add(y)
    return seen


def full_test():
    good=bridged=edges=0
    # All connected internal graphs U of order 1..4 and choices of
    # nonempty x,U and z,U neighbor sets. A parallel z edge can be
    # substituted at the last physical incidence of any verified route.
    for n in range(1,5):
        x,z=n,n+1
        internal=list(combinations(range(n),2))
        all_edges=internal+[(a,b) for a in range(n) for b in [x,z]]
        for value in range(1<<len(all_edges)):
            adj=[set() for _ in range(n+2)]
            old=set()
            for i,(a,b) in enumerate(all_edges):
                if value>>i&1:
                    old.add((a,b))
                    adj[a].add(b)
                    adj[b].add(a)
            if not adj[x] or not adj[z]:
                continue
            if len(reach([a-{x,z} for a in adj],0))<n:
                continue
            adj[x].add(z)
            adj[z].add(x)
            if any(len(reach(adj,x,i))<n+1 for i in range(n)):
                continue
            adj[x].remove(z)
            adj[z].remove(x)
            covered=set()

            def DFS(a,path,used):
                if a==z:
                    covered.update(used)
                    return
                for b in adj[a]-path:
                    DFS(b,path|{b},used|{(min(a,b),max(a,b))})

            DFS(x,{x},set())
            assert old==covered
            good+=1
            edges+=len(old)
            bridged+=len(adj[x])==1 or len(adj[z])==1
    print('Hanging support cases',good,'leaf-contact cases',bridged,
          'possible expensive edges',edges)


def greedy():
    # Model same-label and intersection blocking separately, retaining
    # one candidate per source interval.
    rng=Random(64446)
    cases=chosen=0
    for _ in range(5000):
        D=rng.randint(10,100)
        R=rng.randint(D,5*D)
        n=rng.randint(3,90)
        hubs=[rng.randrange(D*n) for _ in range(n//3)]
        selected=[]
        bills={}
        for i in range(n):
            a=i*D+rng.randrange(D)
            possible=[j for j,h in enumerate(hubs) if abs(h-a)<=R]
            if possible and rng.getrandbits(1):
                j=rng.choice(possible)
                other=hubs[j]+rng.randint(-R,R)
            else:
                j=None
                other=a+rng.randint(-R,R)
            lo,hi=sorted((a,other))
            blockers=[v for v in selected if
                      max(v[0],lo)<=min(v[1],hi) or j is not None and j==v[2]]
            if blockers:
                v=rng.choice(blockers)
            else:
                v=(lo,hi,j)
                selected.append(v)
                bills[v]=[]
            assert v[0]-2*R<=a<=v[1]+2*R
            bills[v].append(i)
        for v,indices in bills.items():
            assert D*len(indices)<=8*R
        for x,y in combinations(selected,2):
            assert max(x[0],y[0])>min(x[1],y[1])
            assert x[2] is None or x[2]!=y[2]
        assert D*n<=8*R*len(selected)
        chosen+=len(selected)
        cases+=n
    print('Interval charges',cases,'chosen',chosen)


def powers():
    path=Q(204,100)
    radius=Q(102,100)
    cap=Q(5,4)
    rank=Q(97,100)
    assert 1<radius<cap
    assert path==2*radius<3
    assert cap+path==Q(329,100)<8
    assert (1-rank)-Q(51,100)==-Q(48,100)
    assert radius-cap==-Q(23,100)
    assert rank-1==-Q(3,100)
    print('Exponent comparisons passed')


if __name__=='__main__':
    assert __debug__
    full_test()
    greedy()
    powers()
    print('All controls passed')
