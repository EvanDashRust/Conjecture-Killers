"""Finite checks of routing and transition arithmetic; no graph imports."""
from itertools import product, combinations, permutations
from collections import Counter
from random import Random


def tree_case(parent, arrivals, b, protected):
    in_routes = {v:[[v] for _ in range(n)] for v,n in enumerate(arrivals)}
    used = set()
    n_records = 0
    for v in reversed(range(len(parent))):
        routes = in_routes[v]
        if not routes:
            continue
        if v != 0 and len(routes)==1:
            in_routes[parent[v]].append(routes[0]+[parent[v]])
            continue
        if v == 0 and not protected and len(routes)==1:
            continue
        if len(routes)>=b:
            keep = routes
            n_records += len(keep)
        elif v == 0 and protected:
            keep = routes[:1]
            n_records += 1
        else:
            keep = routes[:2]
            n_records += 1
        seen = Counter(x for p in keep for x in p)
        assert seen[v]==len(keep) and all(cnt==1 for x,cnt in seen.items() if x!=v)
        assert not set(seen) & used
        if protected and 0 in seen:
            assert v==0 and (len(keep)==1 or len(keep)>=b)
        used.update(seen)
    assert n_records*b >= sum(arrivals)-int(not protected)


def tree_tests():
    total=0
    for n in range(1,6):
        for tail in product(*(range(i) for i in range(1,n))):
            for incoming in product(range(4),repeat=n):
                for b,p in product((2,3,5), (False,True)):
                    tree_case((-1,)+tail,incoming,b,p)
                    total+=1
    print("rooted tree arrival cases",total)


def transition_test():
    assignments = cases = 0
    for n in range(2,10):
        for word in product(range(3),repeat=n):
            if not (1 in word and 2 in word):
                continue
            assignments += 1
            a,b = sorted((1,2), key=word.index)
            r = word.index(b)
            l = max(i for i in range(r) if word[i]==a)
            assert l < r and all(v==0 for v in word[l+1:r])
            min_gap,x,y = min((abs(i-j),i,j)
                              for i,c in enumerate(word) if c==a
                              for j,d in enumerate(word) if d==b)
            assert min_gap and all(z==0 for z in word[min(x,y)+1:max(x,y)])
    for U,Va,Vb,Vc,Wa,Wb,Wc in product(range(2),repeat=7):
        V,W = (Va,Vb,Vc),(Wa,Wb,Wc)
        delta = lambda a,b: U^V[a]^W[b]
        for i,j,k in permutations(range(3)):
            assert delta(i,i) == delta(i,j)^delta(k,j)^delta(k,i)
            cases+=1
    print("ordered donor supports, parity diagonals",assignments,cases)


def k4_test():
    turns = [(v,i,j) for v in range(4)
             for i,j in combinations([w for w in range(4) if v!=w],2)]
    edges = list(combinations(range(4),2))
    circuits = list(combinations(range(4),3))+[(0,1,2,3),(0,1,3,2),(0,2,1,3)]
    masks=[]
    for seq in circuits:
        mask=0
        for k,y in enumerate(seq):
            x,z=seq[k-1],seq[(k+1)%len(seq)]
            mask ^= 1<<edges.index(tuple(sorted((x,y))))
            mask ^= 1<<(6+turns.index((y,min(x,z),max(x,z))))
        masks.append(mask)
    for ass in range(1<<18):
        parities = [(ass&mask).bit_count()%2 for mask in masks]
        assert sum(parities)%2==0 and 0 in parities
    print("K4 edge and transition parity assignments",ass+1)

def reached(graph,starts,cut):
    vertices = set(starts)-set(cut)
    queue = list(vertices)
    for v in queue:
        for w in graph[v]:
            if w not in vertices and w not in cut:
                vertices.add(w)
                queue.append(w)
    return vertices


def separator_tests():
    rng=Random(2026123005)
    tested=0
    pairs=0
    trivial=0
    for _ in range(120):
        G={}
        def site():
            i=len(G)
            G[i]=set()
            return i
        def edge(i,j):
            G[i].add(j)
            G[j].add(i)
        data=[]
        source=set()
        exterior=set()
        rank=rng.randint(1,4)
        for t in range(3):
            cycle=[site() for _ in range(6)]
            for i,x in enumerate(cycle):
                edge(x,cycle[i-1])
            links=[]
            inside=set(cycle)
            for x in cycle[:rank]:
                path=[x]+[site() for _ in range(rng.randrange(4))]
                for i,j in zip(path,path[1:]):
                    edge(i,j)
                links.append(path)
                boundary=rng.randrange(len(path))
                inside.update(path[:boundary+1])
                exterior.update(path[boundary:])
                source.add(path[-1])
                trivial += len(path)==1
            for x,y in combinations(sorted(inside),2):
                if rng.random()<.15:
                    edge(x,y)
            data.append((cycle,links))
        for x,y in combinations(sorted(exterior),2):
            if rng.random()<.18:
                edge(x,y)
        cells=[]
        for cycle,links in data:
            pool=[]
            for hits in product(*links):
                Z=set(hits)
                inside=reached(G,cycle,Z)
                if inside&source:
                    continue
                tested+=1
                assert set(cycle)<=inside|Z
                outward=set()
                for path,z in zip(links,hits):
                    i=path.index(z)
                    assert set(path[:i])<=inside
                    outward.update(path[i+1:])
                assert not (outward & (inside | Z))
                pool.append(inside | Z | outward)
            assert pool
            cells.append(pool)
        for first,second in combinations(cells,2):
            for u,v in product(first,second):
                assert not (u&v)
                pairs+=1
    print("individual separators, joint support pairs, trivial links",tested,pairs,trivial)


if __name__=="__main__":
    tree_tests()
    transition_test()
    k4_test()
    separator_tests()
