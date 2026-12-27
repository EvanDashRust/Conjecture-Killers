"""Synthetic local tests of high_separator_gap.md. No search for a minimum."""
from itertools import permutations,product,combinations


def graph(edges):
    g={}
    for x,y in edges:
        assert x!=y
        g.setdefault(x,set()).add(y);g.setdefault(y,set()).add(x)
    return g


def paths(g,x,y):
    stack=[(x,)]
    while stack:
        p=stack.pop()
        if p[-1]==y:
            yield p
        else:
            for z in g[p[-1]]:
                if z not in p:stack.append(p+(z,))


def cycles(g):
    ans=set()
    for x in g:
        stack=[(x,)]
        while stack:
            p=stack.pop()
            for y in g[p[-1]]:
                if y==x and len(p)>2 and p[1]<p[-1]:ans.add(len(p))
                if y>x and y not in p:stack.append(p+(y,))
    return ans


def payments():
    U=[(a,d-a) for d in range(5,11) for a in range(d+1)]
    count=0
    for r in (1,2,3):
        for cut in product(U,repeat=r):
            count+=1
            left,right=zip(*cut)
            wa={i for i,a in enumerate(left) if 1<=a<=2}
            wb={i for i,a in enumerate(right) if 1<=a<=2}
            assert not wa&wb
            if max(left)>=3 and max(right)>=3:
                assert max(len(wa),len(wb))<=2 and min(len(wa),len(wb))<=1
            if len(wa)>=2 and len(wb)>=1:
                assert r==3 and len(wa)==2 and len(wb)==1
                j,=wb
                assert left[j]>right[j] and all(right[i]>left[i] for i in wa)
    print('high contact splits checked',count)


def check_matrix():
    rows=0
    for mask in range(512):
        def hit(i,j):return bool(mask&(1<<(3*i+j)))
        prop=all(any(hit(i,p[i]) for i in range(3)) for p in permutations(range(3)))
        row=any(all(hit(i,j) for j in range(3)) for i in range(3))
        col=any(all(hit(i,j) for i in range(3)) for j in range(3))
        box=any(all(hit(i,j) for i in S for j in T)
                for S in combinations(range(3),2) for T in combinations(range(3),2))
        assert prop==(row or col or box)
        rows+=prop
    print('hitting matrices',rows,'of 512 checked')


def seams():
    # K4 minus one edge, and K4 with one edge replaced by a 3-edge path.
    # Ports 0,1 are respectively nonadjacent and adjacent.
    F=[(0,2),(0,3),(1,2),(1,3),(2,3)]
    G=[(2,4),(2,5),(3,4),(3,5),(4,5),(2,0),(0,1),(1,3)]
    steps=duplicate=double=0
    for P,Q in product([F,G],repeat=2):
        p,q=graph(P),graph(Q)
        old=cycles(p)|cycles(q)
        for a,b in product(sorted(set(p)-{0,1}),sorted(set(q)-{0,1})):
            three=[0,1,a]
            for perm in permutations([0,1,b]):
                assignment=dict(zip(three,perm))
                for prices in product((0,1),repeat=3):
                    steps+=1
                    cost=dict(zip(three,prices))
                    rename={j:10+j for j in q}
                    E=list(P)
                    for i,j in assignment.items():
                        if cost[i]:E.append((i,rename[j]))
                        else:rename[j]=i
                    E.extend((rename[i],rename[j]) for i,j in Q)
                    R=graph(E)
                    j=sum(prices)
                    assert len(R)==len(p)+len(q)-3+j
                    losses=len(E)-sum(map(len,R.values()))//2
                    duplicate+=losses>0
                    double+=losses>1
                    assert sum(max(0,3-len(row)) for row in R.values())<=1
                    if j>=1 or (P==F and Q==F):
                        assert min(map(len,R.values()))>=3
                    expected=set(old)
                    for k in three:
                        x,y=sorted(set(three)-{k})
                        for path in paths(p,x,y):
                            for route in paths(q,assignment[x],assignment[y]):
                                if cost[k]==0 and k in path and assignment[k] in route:continue
                                val=len(path)+len(route)-2+cost[x]+cost[y]
                                if val>=3:expected.add(val)
                    assert cycles(R)==expected
    print('checked',steps,'triple layouts,',duplicate,
          'duplicate cases including',double,'double losses')


if __name__=='__main__':
    payments()
    check_matrix()
    seams()
