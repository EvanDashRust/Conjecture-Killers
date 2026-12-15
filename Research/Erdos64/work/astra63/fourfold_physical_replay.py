"""Check genuinely embedded routes, including a failure of unseparated hubs."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def attach(polygons):
    # Corner i is the triangle endpoint of the stub from polygon site i.
    total = sum(map(len, polygons))
    by_label = defaultdict(list)
    edges = set()
    rings = []
    def add(a, b):
        assert a != b
        e = tuple(sorted((a,b)))
        assert e not in edges
        edges.add(e)
    idx = 0
    for p in polygons:
        ring = list(range(idx,idx + len(p)))
        rings.append(ring)
        for j,i in enumerate(ring):
            by_label[p[j]].append(i+total)
            add(i, i+total)
            add(i, ring[(j+1)%len(p)])
        idx += len(p)
    assert all(len(c)==3 for c in by_label.values())
    for corners in by_label.values():
        for j,u in enumerate(corners):
            add(u,corners[(j+1)%3])
    assert Counter(v for e in edges for v in e)=={v:3 for v in range(total*2)}
    return total,by_label,edges,rings


def certified_cycle(path, edges):
    assert len(path)>=3 and len(set(path))==len(path)
    assert all(tuple(sorted((u,v))) in edges for u,v in zip(path,path[1:]+path[:1]))


def simple_orders(adjacency):
    for s in adjacency:
        def go(path):
            for w in sorted(adjacency[path[-1]]):
                if w == s and len(path)>=3 and path[1] < path[-1]:
                    yield path
                elif w>s and w not in path:
                    yield from go(path+[w])
        yield from go([s])


def one_hub(polygons):
    total,corners,edges,rings = attach(polygons)
    label={w-total:s for s,cr in corners.items() for w in cr}
    u=rings[0][0]
    hub=label[u]
    adj=defaultdict(dict)
    def link(a,b,walk):
        if a==b or a in adj[b]:
            raise ValueError('surrogate loop or parallel')
        adj[a][b]=walk
        adj[b][a]=walk[::-1]
    first=rings[0]
    for n in [first[1],first[-1]]:
        link(hub,label[n],[u,n,n+total])
    for group in [first[2:-1]]+rings[1:]:
        assert len(group)%2==0
        for i,j in zip(group[::2],group[1::2]):
            link(label[i],label[j],[total+i,i,j,total+j])
    def routes(s,a,b):
        if a==b:
            assert a==u
            return [[a]]
        p=[a,u+total] if a==u else [a]
        q=[u+total,b] if b==u else [b]
        x,y=p[-1],q[0]
        z,=set(corners[s])-{x,y}
        return [p+q,p+[z]+q]
    verified=0
    dyadic=0
    for seq in simple_orders(adj):
        h=len(seq)
        outgoing=[adj[s][seq[(j+1)%h]] for j,s in enumerate(seq)]
        turns=[routes(s,outgoing[j-1][-1],outgoing[j][0]) for j,s in enumerate(seq)]
        exceptions=sum(len(t)==1 for t in turns)
        prices=set()
        for transits in product(*turns):
            path=[]
            for t,p in zip(transits,outgoing):
                path+=t[:-1]+p[:-1]
            certified_cycle(path,edges)
            prices.add(len(path))
            verified+=1
        assert prices==set(range(4*h-3*exceptions,5*h-4*exceptions+1))
        if h>=4 and h & (h-1)==0:
            assert 4*h in prices
            dyadic+=1
    assert dyadic>0
    return verified,dyadic


def conflict():
    polygons=[[0,2,4,5,3],[1,2,6,7,3]]
    quota=Counter(v for p in polygons for v in p)
    fill=[i for i in range(8) for _ in range(3-quota[i])]
    Random(64).shuffle(fill)
    total,corners,edges,rings=attach(polygons+[fill])
    spine=[rings[0],rings[1]]
    # Only the two pentagons and the two triangles labelled 2,3 supply routes.
    # Their unused corners can be used on a triangle's longer internal arc.
    def arc(r, reverse):
        return [r[1],r[0],r[-1]] if not reverse else r[1:]
    seen=set()
    for i,j,k,l in product(range(2),repeat=4):
        a,b=arc(spine[0],i),arc(spine[1],j)[::-1]
        def transfer(u,v,s,long):
            x,y=total+u,total+v
            z,=set(corners[s])-{x,y}
            return [x,z,y] if long else [x,y]
        path=a+transfer(a[-1],b[0],3,k)+b+transfer(b[-1],a[0],2,l)
        certified_cycle(path,edges)
        seen.add(len(path))
    assert seen==set(range(10,15))
    return sorted(seen)


if __name__=='__main__':
    rng=Random(6404)
    base=[0,1,3,4,2]
    rest=[i for i in range(5) for _ in range(2)]
    solved=Counter()
    for _ in range(2000):
        rng.shuffle(rest)
        try:
            count,dyadic=one_hub([base,rest])
        except ValueError:
            continue
        solved['simple donors']+=1
        solved['simple lifts']+=count
        solved['dyadic donor circuits']+=dyadic
    assert solved['simple donors']>0
    print('seed 6404, fixed pentagon and 2000 shuffles of a decagon',dict(solved))
    print('48-vertex cubic two-hub control, selected 4-circuit lengths',conflict())
