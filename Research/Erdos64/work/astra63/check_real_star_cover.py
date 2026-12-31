"""Controls of real_star_cover.md.  Standard Python 3.

Synthetic blocks are cycles and bridges, without degree or exclusion
requirements. Simulates the tree, contacts, grouping and actual traversals,
not the hypothetical one-defect comparisons or the large-order results.
"""
from random import Random
from collections import Counter
from itertools import combinations
rng=Random(23172);stats=Counter()

def trial(tag):
    # Nonnegative tree sites are real. Negative names are block centers.
    tree={0:set()};adj={0:set()};parent={0:None};order=[0];blocks={}
    n=rng.randint(8,65)
    for b in range(-1,-n-1,-1):
        p=0 if tag%4==0 and rng.random()<.6 else rng.randrange(len(adj))
        order.append(b);parent[b]=p;tree[p].add(b);tree[b]={p}
        vertices=[p]
        for _ in range(rng.randint(1,5)):
            u=len(adj)
            adj[u]=set();tree[u]={b};parent[u]=b
            tree[b].add(u);order.append(u);vertices.append(u)
        blocks[b]=vertices
        for u,v in zip(vertices,vertices[1:]+vertices[:1]):
            adj[u].add(v);adj[v].add(u)
    A={x for x in adj if rng.random()<(tag%9+1)/11}
    desc={}
    heavy=set()
    for v in reversed(order):
        desc[v]=set()
        for w in tree[v]-{parent[v]}:
            desc[v].update(desc[w])
            if w>=0:desc[v].add(w)
        if len(A&desc[v])>=3:
            heavy.add(v)
    stats['physical test trees']+=1
    if not heavy:
        assert len(A)<=3
        return
    assert all(parent[v] in heavy or v==0 for v in heavy)
    L={x for x in heavy if not ((tree[x]-{parent[x]})&heavy)}
    def check(bags):
        seen=set();poles={p for p,D in bags}
        for p,D in bags:
            assert not D&seen and not D&poles and len(D&A)>=3
            outside=set().union(*(adj[x] for x in D))-D
            assert outside=={p}
            seen.update(D)
        stats['disjoint batches with one outside pole']+=len(bags)
    check([(v if v>=0 else parent[v],desc[v]) for v in L])
    centers=heavy&blocks.keys()
    bases=set().union(*(set(blocks[b]) for b in centers))
    if not centers:
        assert L=={0};return
    assert 0 in bases
    first={b for b in blocks if b not in centers and parent[b] in bases}
    assigned={};batches=[]
    omitted=set()
    for v in bases:
        bag=set();candidates=[]
        for b in tree[v]&first:
            assert parent[b]==v
            part=desc[b]
            assert not part & bases
            if part&A:
                candidates.append(b);bag.update(part)
                if len(A&bag)>=3:
                    assert len(A&bag)<=4
                    omitted.update(A&bag)
                    batches.append((v,bag))
                    bag=set();candidates=[]
        keep=(bag|{v})&A
        assert len(keep)<=3
        if keep:
            label=v if v in A else min(keep)
            assigned[v]=(label,bag)
    check(batches)
    assert len(assigned)*3+len(omitted)>=len(A)
    assert len(assigned)==len(set(v for v,D in assigned.values()))
    # Construct a route in T to a retained assignment.
    arms={};internal=set()
    for v,(y,D) in assigned.items():
        if v==y:arms[v]=[v];continue
        queue=[v];pre={v:None}
        for x in queue:
            if y in pre:break
            for w in adj[x]&D:
                if w not in pre:pre[w]=x;queue.append(w)
        rev=[y]
        while rev[-1]!=v:rev.append(pre[rev[-1]])
        assert internal.isdisjoint(rev[:-1]);internal.update(rev[:-1])
        assert not bases.intersection(rev[:-1])
        arms[v]=rev[::-1]
        stats['private hanging approaches']+=1

    # Incidence tree of all heavy block centers and common real sites.
    keep={v for v in bases if len(tree[v]&centers)>1}
    seed=centers|keep
    sub={x:tree[x]&seed for x in seed}
    branch={x for x in seed if len(sub[x])>=3}
    assert sum(len(sub[x]) for x in branch)<=3*(len(L)+1)
    nxt={c:set() for c in centers}
    for v in keep-branch:
        a,b=sub[v]
        if a not in branch and b not in branch:
            nxt[a].add(b);nxt[b].add(a)
    groups=[]
    live=set(centers)
    while live:
        x=next(c for c in live if len(nxt[c])<2)
        trail=[x];live.remove(x)
        while nxt[trail[-1]]&live:
            x,=nxt[trail[-1]]&live
            trail.append(x);live.remove(x)
        groups.append(trail)
    members=[set().union(*(set(blocks[b]) for b in chain)) for chain in groups]
    seen=Counter(v for names in members for v in names)
    assert len(groups)<=10*(1+len(L))
    assert sum(c for c in seen.values() if c>1)<=20*(1+len(L))
    stats['linear chains of blocks']+=len(groups)
    meet={v for v,c in seen.items() if c>1}

    def paths(chain,x,y,middle=None):
        # Use actual path pieces in the consecutive blocks. End blocks
        # can wind in either direction. The inversion handles joint ties.
        positions={z:[j for j,b in enumerate(chain) if z in blocks[b]]
                   for z in (x,y)}
        i,j=next(iter(sorted(((a,b) for a in positions[x] for b in positions[y]),
                             key=lambda ab:abs(ab[0]-ab[1]))))
        if i>j:
            path=paths(chain,y,x,middle)
            return path[::-1] if path else None
        route=[x];current=x
        for t in range(i,j+1):
            sites=blocks[chain[t]]
            if t==j:end=y
            else:end,=set(sites)&set(blocks[chain[t+1]])
            a,b=sites.index(current),sites.index(end)
            turns=[]
            for direction in (1,-1):
                z=a;step=[]
                while z!=b:
                    z=(z+direction)%len(sites);step.append(sites[z])
                turns.append(step)
            take=max(turns,key=lambda p:(middle in p,len(p)))
            route+=take;current=end
        assert len(set(route))==len(route) and route[0]==x and route[-1]==y
        assert all(v in adj[u] for u,v in zip(route,route[1:]))
        return route if middle is None or middle in route else None

    remaining=set(assigned);allused=set()
    for chain,names in zip(groups,members):
        selected=remaining&names;remaining-=selected
        if len(selected)<3:continue
        for _ in range(min(12,len(selected))):
            a,b,c=rng.sample(sorted(selected),3)
            assert any(paths(chain,x,y,m) for x,y,m in ((a,b,c),(a,c,b),(b,c,a)))
            stats['collinear triples']+=1
        a,b=rng.sample(sorted(selected),2)
        trail=arms[a][::-1]+paths(chain,a,b)[1:]+arms[b][1:]
        assert len(set(trail))==len(trail)
        assert all(v in adj[u] for u,v in zip(trail,trail[1:]))
        assert trail[0] in A and trail[-1] in A
        assert not (set(trail)-meet)&allused
        allused.update(set(trail)-meet)
        stats['true terminal routes, disjoint after cutting shared sites']+=1
    assert not remaining

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    for i in range(1400):trial(i)
    for key,value in stats.items():print(key,value)
    print("all assertions passed")
