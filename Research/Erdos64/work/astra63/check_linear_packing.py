"""Finite controls for the incidence renewal argument. Python >=3.10."""
from itertools import combinations, product
from math import gcd


def two(n):
    return n & -n


def powers(g):
    result=set()
    x=two(g)%g
    while x not in result:
        result.add(x)
        x = (x*2)%g
    return result


def check_mod():
    count=0
    for g in range(1,145):
        odd=g//two(g)
        dyadic=powers(g)
        for c in [1,2,4,8,16,32,64,128]:
            if 2*c%two(g)==0:
                assert 2*c%g in dyadic
            for b in range(1,55):
                if c%two(b):
                    continue
                k=next(x for x in range(0,g,odd) if (2*c+2*x*b)%two(g)==0)
                r=(2*c+2*k*b)%g
                assert r in dyadic
                s=(0,2,0,1)*k+(0,2,1)*(2*g-k)
                assert s[0]==0 and s[-1]==1
                assert all(x!=y for x,y in zip(s,s[1:]))
                assert [s.count(i) for i in range(3)]==[2*g+k,2*g,2*g]
                count+=1
    print('Paid residues and three-bin words',count)


def check_lifts():
    count=0
    for a,b,c,h in product(range(1,27),repeat=4):
        g=gcd(c-a+h,c-a-h,c+a-h)
        assert (2*a)%g==(2*c)%g==0
        other=13
        arm=c
        base=2*arm+a+b
        for path in [(0,1),(0,2,0,1),(0,2,1,2,1),(0,1,0,2,1)]:
            turn=(a,b,other)
            actual=base+sum(turn[i]+turn[j] for i,j in zip(path,path[1:]))
            assert actual==2*arm+2*sum(turn[i] for i in path)
        count+=1
    print('Cluster periods and paid paths',count)
    count=0
    for x in combinations(range(36),4):
        for base in (0,1,7):
            m=[[base+abs(i-j) for j in x] for i in x]
            assert m[1][0]-m[2][0]-m[1][3]+m[2][3]==2*(x[1]-x[2])
            count+=1
    print('Four-tip period identities',count)


def paths(neighbors,x,goal,blocked):
    if x in blocked:
        return
    if x==goal:
        yield {x}
        return
    for y in neighbors[x]-blocked:
        for s in paths(neighbors,y,goal,blocked|{x}):
            yield s|{x}


def reach(neighbors,x,blocked):
    result=set()
    todo={x}-blocked
    while todo:
        u=todo.pop()
        result.add(u)
        todo.update(neighbors[u]-result-blocked)
    return result


def check_prefix():
    # Omit t as in W-t. Enumerate six remaining vertices. The path
    # begins at x=0 and each specified w is on the original tail.
    n=6
    total=nontrivial=0
    for u in range(1,n):
        path={(i,i+1) for i in range(u)}
        tail=[e for e in combinations(range(n),2) if e not in path]
        for mask in range(1<<len(tail)):
            graph=[set() for _ in range(n)]
            edges=path|{e for i,e in enumerate(tail) if mask>>i&1}
            for i,j in edges:
                graph[i].add(j)
                graph[j].add(i)
            deleted=[reach(graph,0,{i}) for i in range(u)]
            for w in range(u):
                y=max(i for i in range(u) if not {w,u}&deleted[i])
                assert y<=w
                D=deleted[y]
                assert not D&set(range(y,u+1))
                if y!=w:
                    nontrivial+=1
                    assert any(not (a&b)-{y}
                               for a in paths(graph,y,u,D)
                               for b in paths(graph,y,w,D))
                total+=1
    print('Prefix and portal tests',total,'including nontrivial fans',nontrivial)


if __name__=='__main__':
    assert __debug__
    check_mod()
    check_lifts()
    check_prefix()
    print('All controls passed')
