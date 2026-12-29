"""Finite endpoint parity and physical glue controls."""
from itertools import product
from random import Random


def trails(left,right):
    n=len(left)
    graph=[[] for _ in range(n+1)]
    for i in range(n):
        for a in [0,1]:
            for b in [0,1]:
                x,y=(left[i] if a else i),(right[i] if b else i+1)
                if x==y:
                    continue
                graph[x].append((y,i,a,b,1))
                graph[y].append((x,i,a,b,-1))

    def DFS(u,taken,sites,trail):
        if u==n:
            if len(trail)==n:
                yield trail
            return
        for v,i,a,b,d in graph[u]:
            if v in sites or i in taken:
                continue
            yield from DFS(v,taken|{i},sites|{v},trail+[(i,a,b,d)])
    yield from DFS(0,set(),{0},[])


def path_check(t,n,rng):
    # Checkpoint neighborhoods radius 2, endpoint shifts 25..35,
    # alternative private arms of length 1..6.
    current=0
    used={0}
    bill=0
    nalt=0

    def new_site(v):
        nonlocal current,bill
        assert v not in used
        used.add(v)
        current=v
        bill+=1

    def rail(y):
        assert abs(current-y)<200
        while current!=y:
            new_site(current+(1 if current<y else -1))

    def jump(y,j):
        nonlocal nalt
        nalt+=1
        for k in range(rng.randrange(6)):
            new_site(-100-10*j-k)
        new_site(y)
    coord=lambda v:max(0,min(100*n,100*v+rng.randint(-2,2)))

    x=0
    for j,(i,a,b,orientation) in enumerate(t):
        if orientation==1:
            o=100*i
            u,v=left[i] if a else i,right[i] if b else i+1
        else:
            o=100*(i+1)
            u,v=right[i] if b else i+1,left[i] if a else i
            a,b=b,a
        assert x==u
        x=v
        if a:
            rail(coord(u))
            jump(o+orientation*rng.randint(25,35),2*j)
        if b:
            rail(o+orientation*rng.randint(65,75))
            jump(coord(v),2*j+1)
        else:
            rail(o+orientation*60)
    assert x==n
    rail(100*n)
    assert 1<=100*n-bill<=37*nalt


if __name__=='__main__':
    assert __debug__
    rng=Random(64452)
    for n in range(1,6):
        count=sample=0
        L=[[j for j in range(n+1) if j!=i] for i in range(n)]
        R=[[j for j in range(n+1) if j!=i+1] for i in range(n)]
        if n<4:
            cases=product(*L,*R)
        else:
            cases=([rng.choice(A) for A in L+R] for _ in range(3500))
        for case in cases:
            left,right=case[:n],case[n:]
            found=list(trails(left,right))
            assert len(found)>=2 and len(found)%2==0
            count+=1
            for path in found:
                if any(a or b for _,a,b,_ in path):
                    path_check(path,n,rng)
                    sample+=1
        print('Segments',n,'endpoint systems',count,'nontrivial lifts',sample)
    print('All checks passed')
