"""Check the joint charge at every small eligible cut, with arbitrary incidence labels."""

from itertools import combinations, product
from collections import Counter


def components(V,N):
    V=set(V)
    while V:
        seed=V.pop()
        stack=[seed]
        result={seed}
        while stack:
            x=stack.pop()
            for v in list(N[x]&V):
                V.remove(v)
                result.add(v)
                stack.append(v)
        yield result


def check(n):
    pairs=list(combinations(range(n),2))
    V=set(range(n))
    keys=Counter()
    for mask in range(1<<len(pairs)):
        N=[set() for _ in range(n)]
        for j,(x,y) in enumerate(pairs):
            if mask>>j & 1:
                N[x].add(y)
                N[y].add(x)
        vertices=set(V)
        order={}
        while vertices:
            x=min(vertices, key=lambda u: len(N[u]&vertices))
            if len(N[x]&vertices)>2:break
            order[x]=len(order)
            vertices.remove(x)
        if vertices:continue
        keys['graphs']+=1
        above=[{y for y in N[x] if order[y]>order[x]} for x in V]
        full=[x for x in V if len(N[x])>=3]
        for assignment in product(range(3),repeat=len(full)):
            U={x for x,i in zip(full,assignment) if i==1}
            K={x for x,i in zip(full,assignment) if i==2}
            if not U:continue
            S=V-U-K
            groups={x:{x} for x in U}
            for comp in components(K,N):
                roots=set().union(*(N[y] for y in comp)) & U
                if len(roots)>1:break
                if roots:
                    groups[roots.pop()].update(comp)
            else:
                hit=set().union(*(above[s] for s in S))
                Z={x for x in U if groups[x]&hit}
                assert len(Z)<=2*len(S)
                loss={x:len(N[x]-U) for x in U}
                for x in U-Z:
                    assert min(groups[x],key=order.get)==x
                    assert loss[x]+len(above[x]&U)<=2
                for tree in components({x for x in U-Z if loss[x]},N):
                    assert sum(len(N[x]&tree) for x in tree)==2*(len(tree)-1)
                    assert sum(loss[x]==2 for x in tree)<=1
                keys['cuts']+=1
                keys['retained']+=len(U-Z)
                keys['hanging']+=sum(len(groups[x])-1 for x in U)
    print(n, sorted(keys.items()))


if __name__=='__main__':
    for n in range(3,7):
        check(n)
