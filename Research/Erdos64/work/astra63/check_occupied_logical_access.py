"""Finite controls for priced arms and logical-length transfers."""
from itertools import permutations, combinations
from fractions import Fraction
from random import Random


def reversals():
    tests = 0
    for n in range(3,8):
        P = list(permutations(range(1,n)))
        # Cyclic order expressed as a set of directed adjacencies.
        directed = []
        for row in P:
            order = (0,)+row
            directed.append(set(zip(order,order[1:]+order[:1])))
        a = directed[0]
        for b in directed:
            rb = {(y,x) for x,y in b}
            first = n-len(a&rb)
            for c in directed:
                second = n-len(rb&c)
                third = n-len(a&{(y,x) for x,y in c})
                assert first+second+third>=n
                tests+=1
    print("three cyclic orders",tests)


def sampling():
    count = 0
    for t in (16,32,64,128):
        for r in range(t,2*t):
            p = Fraction(1,2*t)
            lower = (r*(r-1)//2-2*r)*p*p*(1-p)**(r-2)
            assert lower > Fraction(1,64)
            count += 1
    print("two-bin sampling bounds",count)
    assert Fraction(95,100)*3 > 2+Fraction(1,100)
    for C in (2,2**39,2**256):
        for m in (10**3,10**40):
            for q in (m//8,m//10):
                r = (C+1)*10**6
                j = r//(200*(C+1))
                p = q*(r-j)-(C+1)*(m+2+q*j)
                assert 2*p >= q*r


def connected(block, deleted=None):
    todo = set(block)-{deleted}
    if not todo:
        return True
    fringe = {next(iter(todo))}
    while fringe:
        u = fringe.pop()
        todo.remove(u)
        fringe |= block[u]&todo
    return not todo


def two(block):
    return len(block)>=3 and all(connected(block,i) for i in block)


def projection():
    rng = Random(542)
    checked = links = 0
    for _ in range(5000):
        n = rng.randrange(3,10)
        G = {v:set() for v in range(n)}
        S = {v:set() for v in G}
        def join(u,v):
            G[u].add(v)
            G[v].add(u)
        def segment(a,b):
            u=a
            for _ in range(rng.randrange(1,4)):
                x=len(G)
                G[x]=set()
                join(u,x)
                u=x
            join(u,b)
        for a,b in combinations(range(n),2):
            if rng.randrange(5) and (b-a) not in (1,n-1):
                continue
            if (b-a) not in (1,n-1) and rng.randrange(3)==0:
                continue
            if rng.randrange(3):
                segment(a,b)
                if rng.randrange(2):
                    segment(a,b)
            else:
                join(a,b)
        # Recover just the through pairs of a partial physical block.
        if rng.randrange(2):
            for j in range(rng.randrange(len(G)//6+1)):
                a=rng.randrange(n,len(G)) if len(G)>n else rng.randrange(n)
                if a not in G:
                    continue
                for v in G[a]:
                    G[v].remove(a)
                del G[a]
        if not two(G):
            continue
        S = {v:set() for v in G if v<n}
        for a in S:
            done={a}
            stack=[a]
            while stack:
                x=stack.pop()
                for y in G[x]-done:
                    done.add(y)
                    if y<n:
                        S[a].add(y)
                    else:
                        stack.append(y)
        if len(S)>=3:
            assert all(a in S[b] for a in S for b in S[a])
            assert two(S)
            checked+=1
            links+=sum(map(len,S.values()))//2
    print("projected physical blocks",checked,"through edges",links)


if __name__ == "__main__":
    reversals()
    sampling()
    projection()
