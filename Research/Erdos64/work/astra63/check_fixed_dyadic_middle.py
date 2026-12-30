"""Finite controls for the internal separator and directed owner-cut tests."""
from itertools import combinations
from random import Random

rng=Random(56364)


def reach(adj,v,blocked):
    if v in blocked:
        return set()
    todo=[v]
    seen=set(todo)
    for w in todo:
        for u in adj[w]:
            if u not in seen and u not in blocked:
                todo.append(u)
                seen.add(u)
    return seen


def paths(adj,s,t,forbid):
    stack=[(s,)]
    while stack:
        p=stack.pop()
        if p[-1]==t:
            yield p
            continue
        for u in adj[p[-1]]:
            if u not in forbid and u not in p:
                stack.append(p+(u,))


def test_forward(adj,n,t,j):
    if set(range(t+1,n+1))&reach(adj,1,{t,0}):
        return 0,0
    u=max(i for i in range(1,j+1) if not reach(adj,1,{0,i})&{j,n})
    assert t<=u<=j
    component=reach(adj,1,{0,u})
    assert not component&set(range(u+1,n+1))
    assert set(range(1,u))<=component
    old=tuple(range(u+1))
    for path_j in paths(adj,u,j,component|{0,n}):
        for path_y in paths(adj,u,n,component|{0}|set(path_j[1:])):
            assert len(old+path_j[1:]+path_y[1:])==len(set(old+path_j+path_y))
            return 1,int(len(path_y)-1!=n-u)
    raise AssertionError((adj,t,j,u))

tested=changed=0
for n in range(3,8):
    # Vertices 1..n carry the rooted test, 0 is removed.
    possible=[(i,j) for i,j in combinations(range(1,n+1),2) if j>i+1]
    for mask in range(1<<len(possible)):
        adj=[set() for _ in range(n+1)]
        for a,b in [(i,i+1) for i in range(n)]+[e for i,e in enumerate(possible) if mask>>i&1]:
            adj[a].add(b)
            adj[b].add(a)
        for t in range(2,n):
            for j in range(t,n):
                u,v=test_forward(adj,n,t,j)
                tested+=u
                changed+=v
print("Rooted separators and fans",tested)
print("Fans using a changed y-leg",changed)

tests=0
for _ in range(800):
    k=rng.randint(2,25)
    n=4*k+3
    # First three sites per owner represent the protected paths.
    owners=[i//3 for i in range(3*k)]+[-1]+[None]*(k+2)
    adj=[set() for i in range(n)]
    for _ in range(3*n):
        a,b=rng.sample(range(n),2)
        adj[a].add(b)
        adj[b].add(a)
    named=set(range(3*k+1))
    starts={3*i+1 for i in range(k)}
    targets=named
    tests_list=[(starts,{3*k})]
    for bit in range(k.bit_length()):
        for v in (0,1):
            tests_list.append(({x for x in starts if owners[x]>>bit&1==v},
                               {x for x in range(3*k) if owners[x]>>bit&1!=v}))
    cut=set()
    for a,b in tests_list:
        # Endpoint-only cut, deliberately not minimizing its size.
        for x in a:
            if x in cut:continue
            unseen=reach(adj,x,(named-{x})|cut)
            if any(adj[t]&unseen for t in b-cut):
                cut.add(x)
    for x in starts-cut:
        out=reach(adj,x,(named-{x})|cut)
        assert not any(adj[t]&out for t in targets-cut if owners[t]!=owners[x])
        tests+=1
print("Remaining starts under binary-label cuts",tests)
