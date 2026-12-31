"""Independent finite checks for unpriced_rail_count and all_matching_bands."""
from itertools import permutations, combinations
from random import Random


def verify(perm,prices):
    n=len(perm)
    links={}
    for i in range(n-1):
        for j in (0,n):
            links[i+j,i+j+1]=(1,0)
    for i,j in enumerate(perm):
        links[i,j+n]=(prices[i],prices[i])
    adj=[[] for _ in range(2*n)]
    for a,b in links:
        adj[a].append(b)
        adj[b].append(a)

    def actual(path):
        assert len(set(path))==len(path)
        return tuple(map(sum,zip(*(links[tuple(sorted(e))]
                                    for e in zip(path,path[1:])))))

    # Split first-to-first crossings at their rightmost X visit.
    # Keep the larger bill, append unused X and check simplicity.
    X0, Y0=0,n
    stack=[(X0,)]
    crossing=set()
    splits=0
    while stack:
        p=stack.pop()
        u=p[-1]
        if u==Y0:
            length,bill=actual(p)
            crossing.add(length)
            v=max(j for j in p if j<n)
            k=p.index(v)
            paths=[q+tuple(range(v+1,n)) for q in (p[:k+1],p[k:][::-1])]
            assert max(actual(q)[1] if len(q)>1 else 0 for q in paths)*2>=bill
            splits+=1
        else:
            for v in adj[u]:
                if v not in p:
                    stack.append(p+(v,))
    lam=[i+j+prices[i] for i,j in enumerate(perm)]
    assert set(lam)<=crossing
    tri=0
    for a,b,c in combinations(range(n),3):
        if perm[a]>perm[b]>perm[c]:
            tri+=1
            p=tuple(range(a+1))+tuple(range(n+perm[a],n+perm[b]-1,-1))
            p+=tuple(range(b,c+1))+tuple(range(n+perm[c],n-1,-1))
            assert actual(p)[0]==lam[a]+lam[c]-lam[b]+2*prices[b] in crossing
        if perm[a]>perm[b] and perm[c]>perm[a]:
            delta=b-a+perm[a]-perm[b]-prices[a]-prices[b]
            assert lam[c]-delta in crossing
            assert lam[a]+lam[b]+delta==2*(b+perm[a])
    if len(crossing)==1:
        assert tri==0
    return splits,tri,len(crossing)==1

def main():
    rng=Random(107)
    splits=tri=single=tables=0
    for n in range(2,7):
        for perm in permutations(range(n)):
            cases=([1]*n,[rng.randrange(1,55) for _ in perm],
                   [2*n-i-j for i,j in enumerate(perm)])
            for values in cases:
                a,b,c=verify(perm,values)
                splits+=a
                tri+=b
                single+=c
                tables+=1
    print("order and price tables",tables,"same-side splits",splits)
    print("decreasing triple charges",tri,"singleton menus",single)
    # epsilon = 10^(-4t), compare descent coefficients exactly.
    for t in range(16,128):
        assert 10**11*10**(5*t)<=10**(6*t)
        assert 10**12<10**t
        assert 2*10**6+10**6<10**7
        assert (10**14)**2*4<10**(4*t)
        assert 2*10**5*10**(6*t)<=10**11*10**(6*t)
    print("coefficient tests",112)


if __name__=="__main__":
    main()
