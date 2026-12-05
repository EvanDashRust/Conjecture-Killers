"""Independent width-five closure by nine actual partial graphs and bounded DFS."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations


def cubic(n, edges):
    ports=[]
    for v in range(n):
        ports.extend([v]*(3-sum(v in e for e in edges)))
    return (n,tuple(edges),tuple(ports))


def representatives():
    edge=((0,1),)
    theta=((0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1))
    return [
        (1,(),(0,)*3), (1,(),(0,)*4), (1,(),(0,)*5),
        cubic(2,edge), (2,edge,(0,0,0,1,1)),
        cubic(3,((0,1),(1,2))),
        cubic(5,tuple((i,(i+1)%5) for i in range(5))),
        cubic(7,theta), cubic(9,theta+((3,7),(7,8),(8,6)))
    ]


@lru_cache(None)
def states(d):
    one=[(p,) for p in combinations(range(d),2)]
    two=[]
    for a,b,c,e in combinations(range(d),4):
        two.extend([((a,b),(c,e)),((a,c),(b,e)),((a,e),(b,c))])
    return tuple(one+two)


def adj_and_forbidden(n,edges):
    neighbors=[set() for _ in range(n)]
    for u,v in edges:
        if v in neighbors[u]:
            return None  # two parallel true links
        assert u!=v
        neighbors[u].add(v)
        neighbors[v].add(u)
    def follow(start,here,path):
        if len(path) in (3,4,8) and start in neighbors[here]:
            return True
        for w in neighbors[here]:
            if w>start and w not in path and len(path)<8:
                if follow(start,w,path+(w,)):
                    return True
        return False
    if any(follow(u,u,(u,)) for u in range(n)):
        return None
    return neighbors


def physical_bank(graph,neighbors):
    _,_,ports=graph
    path_sets={}
    def search(here,target,sites,length,record):
        if here==target:
            record.add(sites)
            return
        if length<8:
            for z in neighbors[here]:
                if not (sites&(1<<z)):
                    search(z,target,sites|(1<<z),length+1,record)
    for i,j in combinations(range(len(ports)),2):
        paths=set()
        search(ports[i],ports[j],1<<ports[i],1,paths)
        path_sets[i,j]=paths
    result=[]
    for req in states(len(ports)):
        mask=0
        if len(req)==1:
            for p in path_sets[req[0]]:
                mask |= 1<<p.bit_count()
        else:
            for p in path_sets[req[0]]:
                for q in path_sets[req[1]]:
                    if not p&q:
                        mask |= 1<<(p|q).bit_count()
        result.append(mask & 511)
    return tuple(result)


def label_versions(bank,d):
    st=states(d)
    versions=set()
    for p in permutations(range(d)):
        def move(state):
            return tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in state))
        versions.add(tuple(bank[st.index(move(s))] for s in st))
    return versions


def glues(a,b,q):
    na,ea,pa=a
    nb,eb,pb=b
    base=ea+tuple((u+na,v+na) for u,v in eb)
    seen=set()
    for left in combinations(range(len(pa)),q):
        for right in permutations(range(len(pb)),q):
            joins=tuple(sorted((pa[i],na+pb[j]) for i,j in zip(left,right)))
            if joins in seen:
                continue
            seen.add(joins)
            ports=tuple(pa[i] for i in range(len(pa)) if i not in left)+tuple(
                na+pb[j] for j in range(len(pb)) if j not in right)
            yield (na+nb,base+joins,ports)


def main():
    reps=representatives()
    lower={d:set() for d in range(6)}
    canonical={d:[] for d in range(6)}
    for rep in reps:
        d=len(rep[2])
        g=adj_and_forbidden(rep[0],rep[1]);assert g is not None
        variants=label_versions(physical_bank(rep,g),d)
        canonical[d].append(min(variants))
        lower[d].update(variants)
    print('distinct physical canonical banks',
          {d:len(set(v)) for d,v in canonical.items() if v})
    # Distinct physical representatives suffice; a dominated query in a real
    # partial graph contains every one's particular labelled path lengths.
    by_boundary=Counter(); rejected=Counter(); surviving=Counter(); roots=Counter()
    for j,a in enumerate(reps):
        for b in reps[j:]:
            for q in range(1+min(len(a[2]),len(b[2]))):
                d=len(a[2])+len(b[2])-2*q
                if d>5:
                    continue
                for h in glues(a,b,q):
                    by_boundary[d]+=1
                    nb=adj_and_forbidden(h[0],h[1])
                    if nb is None:
                        rejected[d]+=1
                        continue
                    surviving[d]+=1
                    z=physical_bank(h,nb)
                    assert any(all((x & ~y)==0 for x,y in zip(l,z)) for l in lower[d]), (a,b,h,z)
                    if d in (3,4,5):
                        # Restore one physical root joined to every open socket.
                        # Repeated neighbors give parallel edges; neighboring
                        # neighbors give a genuine triangle through the root.
                        tips=h[2]
                        valid=len(set(tips))==d and all(v not in nb[u]
                                   for u,v in combinations(tips,2))
                        if valid:
                            roots[d]+=1
                            raise AssertionError(('closed triangle-free survivor after root removal',h))
    print('glues by boundary',dict(sorted(by_boundary.items())))
    print('forbidden before root',dict(sorted(rejected.items())))
    print('open dominance checks',dict(sorted(surviving.items())))
    print('surviving root tests',dict(roots))
    for group in canonical.values():
        assert len(group)==len(set(group))


if __name__=='__main__':
    main()
