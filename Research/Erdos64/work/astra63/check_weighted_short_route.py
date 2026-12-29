"""Small finite checks of the weighted-geodesic argument."""
from fractions import Fraction as Q
from random import Random
from itertools import combinations


def slope():
    rng=Random(64447)
    runs=0
    for m in range(1,101):
        for _ in range(125):
            p=rng.randint(2,20000)
            data=[(rng.randrange(1,p+1),0)]
            data+=[(rng.randrange(1,p+1),rng.randrange(p+1)) for j in range(m)]
            L=min(u+v for u,v in data)
            # A shorter geometric grid suffices for this numerical test.
            k=min(50,(4*p)//L+1)
            vmin=None
            for j in range(k+1):
                x,y=min(data,key=lambda a:a[0]+(1<<j)*a[1])
                v=x+(1<<j)*y
                if j:
                    assert (1<<(j-1))*y<=v-last
                    if vmin is None or v-last<vmin[0]:
                        vmin=(v-last,x)
                last=v
            assert k*vmin[0]<=p
            assert k*vmin[1]>=k*L-2*p
            runs+=1
    print('Metric grids',runs)


def all_paths(adj,x,goals,blocked):
    if x in goals:
        yield [x]
        return
    for y in adj[x]:
        if y not in blocked:
            for rest in all_paths(adj,y,goals,blocked|{y}):
                yield [x]+rest


def topological():
    # Two rails have level separation 12. Extra edges off the rails cost
    # at most 3. In the absence of a long same-rail return, the two
    # actual same-rail cores must have disjoint interiors with no edge
    # between them. Include cases of single contacts.
    rng=Random(64448)
    tests=nontriv=0
    for turn in range(3000):
        gap=12
        levels=[-2,-1,0,gap,gap+1,gap+2]
        levels += [rng.choice((1,2,3,3,6,9,10,11)) for j in range(7)]
        levels += [1,3,6,9,11]
        X=set(range(3))
        Y=set(range(3,6))
        Z=set(range(6,len(levels)))
        adj={x:{} for x in X|Y|Z}
        for a,b in combinations(adj,2):
            if a not in Z and b not in Z:
                continue
            d=max(1,abs(levels[a]-levels[b]))
            if d<=3 and rng.random()<.12:
                adj[a][b]=adj[b][a]=rng.randint(d,3)
        for a,b in zip([2,13,14,15,16,17],[13,14,15,16,17,3]):
            d=max(1,abs(levels[a]-levels[b]))
            adj[a][b]=adj[b][a]=d
        if turn%5==0:
            adj[1][13]=adj[13][1]=2
            adj[4][17]=adj[17][4]=2
        cores=[]
        exclude=False
        for rail in [X,Y]:
            core=set(rail)
            for a in rail:
                for path in all_paths(adj,a,rail-{a},((X|Y)-rail)|{a}):
                    s=sum(adj[i][j] for i,j in zip(path,path[1:]))
                    if s*3>=gap:
                        exclude=True
                        break
                    core.update(path)
                if exclude:
                    break
            if exclude:
                break
            cores.append(core)
        if exclude:
            continue
        A,B=cores
        assert not A&B and not any(b in adj[a] for a in A for b in B)
        nontriv+=len(A)>3 and len(B)>3
        tests+=1
    print('Two-rail checks',tests,'nontrivial on both sides',nontriv)


def exponents():
    cap=Q(4,1000)
    logical=Q(102,100)
    total=logical+cap
    assert 1+Q(5,1000)<total<Q(104,100)
    assert Q(104,100)-total==Q(16,1000)
    assert Q(-52,100)+(total-1)==Q(-496,1000)
    assert Q(-8,100)+(total-1)==Q(-56,1000)
    assert Q(-496,1000)+Q(24,100)<Q(-8,100)
    assert Q(-2,10)+1-Q(97,100)==Q(-17,100)
    assert Q(-52,100)+1-Q(97,100)==Q(-49,100)
    print('Scale comparisons passed')


if __name__=='__main__':
    assert __debug__
    slope()
    topological()
    exponents()
    print('All checks passed')
