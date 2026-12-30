"""Independent parity checks for the anchored changes and occupied label systems."""
from collections import Counter
from random import Random
from check_even_payment import adj, penalty


def edge(u,v):
    return min(u,v), max(u,v)


def edges(path):
    return {edge(x,y) for x,y in zip(path,path[1:])}


def xor_changes(rng, count, h, short):
    old = set()
    H=set(range(h))
    future=h

    def route(u,v,n):
        nonlocal future
        path=[u]+list(range(future,future+n-1))+[v]
        future+=n-1
        return path

    def install(u,v,n):
        path=route(u,v,n)
        old.update(edges(path))
        return path

    def paid_sector(n):
        a,b=rng.randrange(h),rng.randrange(h)
        rail=install(a,b,n)
        install(a,b,n)
        return rail

    rail=paid_sector(6*count+4)
    receivers=paid_sector(2*count+4)
    edits=[]
    for i in range(count):
        u,x,v,w=rail[6*i+1:6*i+5]
        losses={edge(u,x),edge(v,w)}
        gains=set()
        for where in (u,v,w):
            a,b,c,d=paid_sector(3)
            losses.add(edge(a,b))
            gains.add(edge(where,b))
        if short:
            a,y,c,d=paid_sector(3)
            losses.add(edge(a,y))
        else:
            y=receivers[2*i+1]
        gains.update(edges(route(x,y,20)))
        edits.append((losses,gains))

    assert all(len(v)%2==0 for v in adj(old).values())
    base=penalty(adj(old),H)
    hits=0
    for mask in range(1,1<<count):
        if not short and mask.bit_count()%2:
            continue
        delete=set()
        add=set()
        for i,(losses,gains) in enumerate(edits):
            if (mask>>i)&1:
                delete.update(losses)
                add.update(gains)
        if not short:
            used=[2*i+1 for i in range(count) if (mask>>i)&1]
            for a,b in zip(used[::2],used[1::2]):
                delete.update(edges(receivers[a:b+1]))
        assert delete<=old and not add&old
        updated=(old-delete)|add
        graph=adj(updated)
        if any(len(graph.get(k,()))%2 for k in H):
            continue
        assert all(len(v)%2==0 for v in graph.values())
        assert penalty(graph,H)<=base
        assert len(updated)>len(old)
        hits+=1
    if count>h+1:
        assert hits
    return hits


def label_pairing(rng,n,h):
    H=set(range(h))
    gaps=[]
    current=[]
    for i in range(n):
        if rng.randrange(7):
            current.append(rng.randrange(h))
        else:
            gaps.append(current)
            current=[]
    gaps.append(current)
    pairs=[(a,b) for gap in gaps for a,b in zip(gap[::2],gap[1::2])]
    # Build any maximal acyclic subset, including repeated edges and loops
    # only in the complementary list.
    parent=list(range(h))
    def find(a):
        while a!=parent[a]:
            a=parent[a]
        return a
    tree=[]
    for j,(a,b) in enumerate(pairs):
        i,k=find(a),find(b)
        if i!=k:
            parent[i]=k
            tree.append(j)
    assert len(tree)<h
    for mask in range(1<<len(tree)):
        remove={tree[j] for j in range(len(tree)) if (mask>>j)&1}
        deg=Counter(a for j,pair in enumerate(pairs) if j not in remove for a in pair)
        if all(deg[s]%2==0 for s in H):
            break
    else:
        raise AssertionError("could not find parity correction")
    assert 2*(len(pairs)-len(remove))>=sum(map(len,gaps))-len(gaps)-2*h


if __name__=="__main__":
    rng=Random(2026123006)
    for short in (True,False):
        good=sum(xor_changes(rng,rng.randrange(3,7),rng.randrange(1,5),short)
                 for _ in range(280))
        print("strict free-label improvements",
              "short" if short else "binned",good)
    for _ in range(2000):
        label_pairing(rng,rng.randrange(4,121),rng.randrange(1,9))
    print("occupied label pairings with parity repair",2000)
