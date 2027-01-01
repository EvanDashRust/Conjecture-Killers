"""Fixed donors, damaged fragments, directed ordering, and literal circuit lifts."""
from collections import Counter
from itertools import combinations, permutations
from math import gcd
from random import Random

import networkx as nx

rng=Random(640007)


def giant(g,omit):
    nodes=set(g)-set(omit)
    if not nodes:
        return set()
    comp=max(nx.connected_components(g.subgraph(nodes)),key=len)
    return comp if len(comp)*2>len(g) else set()


def pack(g,cutoff):
    # Exhaust the mutually disjoint families; nonempty families only.
    cs=sorted({frozenset(c) for c in nx.chordless_cycles(g,length_bound=cutoff-1)},
              key=lambda c:(len(c),sorted(c)))
    best=[]
    def rec(available,ch):
        nonlocal best
        if len(ch)+len(available)<len(best):
            return
        if (len(ch),-sum(map(len,ch)))>(len(best),-sum(map(len,best))):
            best=ch
        while available:
            c=available[0]
            available=available[1:]
            rec([d for d in available if not c&d],ch+[c])
    rec(cs,[])
    return best


def damaged():
    tally=Counter()
    for k in range(4,11):
        # Cycle of triangles with optional extra contacts. Some deletions
        # keep the large block but break donors or make new pockets.
        for r in range(5):
            g=nx.Graph()
            for j in range(k):
                nx.add_cycle(g,range(3*j,3*j+3))
                g.add_edge(3*j+1,(3*j+3)%(3*k))
            for _ in range(r):
                a,b=rng.sample(range(k),2)
                g.add_edge(3*a+2,3*b+2)
            if r==1:
                # A second layer with a two-contact cycle at each end.
                for j in (0,1):
                    x=3*k+3*j
                    nx.add_cycle(g,range(x,x+3))
                    g.add_edge(x,j*3)
                    g.add_edge(x+1,j*3+1)
            assert nx.is_biconnected(g)
            donors=pack(g,8)
            original={c:set(g)-giant(g,c) for c in donors}
            assert all(2*len(a)<len(g) for a in original.values())
            for missing in [()] + [(x,) for x in g] + [
                    tuple(rng.sample(list(g),2)) for _ in range(10)]:
                left=g.subgraph(set(g)-set(missing))
                sites=max(nx.biconnected_components(left),key=len,default=set())
                if len(sites)*2<=len(g):
                    continue
                h=g.subgraph(sites)
                full={c for c in donors if c<=sites}
                marks={v for c in donors for v in c&sites if
                       any(hh not in sites for hh in set(g[v]) & c)}
                assert len(marks)<=2*len(set(g)-sites)
                damaged_sites=set().union(*(c&sites for c in donors if c not in full))
                if damaged_sites:
                    assert marks
                    tally["broken states"]+=1
                closures={c:sites-giant(h,c) for c in full}
                if any(len(v)*2>=len(h) for v in closures.values()):
                    continue
                tally["states"]+=1
                for c,d in combinations(full,2):
                    a,b=closures[c],closures[d]
                    assert not a&b or a<b or b<a
                    if d<=(original[c]-c):
                        assert b<a
                    if c<=(original[d]-d):
                        assert a<b
                lost=set()
                for c,a in closures.items():
                    tally["intact"]+=1
                    if a & damaged_sites:
                        assert a & marks
                        tally["charged"]+=1
                    if a & marks or any(b<a for b in closures.values()):
                        continue
                    assert not a & damaged_sites
                    if a==c and original[c]!=c:
                        pocket=original[c]-c
                        assert not pocket&sites
                        assert not pocket&lost
                        lost|=pocket
    assert tally["broken states"] and tally["charged"]
    print("extremal donor states",sorted(tally.items()))


def blocker_cases():
    tally=Counter()
    for s in range(3,66):
        if s in {4,8,16,32,64}:
            continue
        d=(s-1)//2
        assert gcd(s,d)==(2 if s%4==2 else 1)
        for colors in [tuple(i%2 for i in range(s))]+[
                tuple(rng.randrange(3) for i in range(s)) for _ in range(8)]:
            if len(set(colors))==1:
                continue
            def find(j):
                return next(((i,(i+j)%s) for i in range(s)
                             if colors[i]!=colors[(i+j)%s]),None)
            pp=find(d)
            if pp is None:
                assert s%4==2
                assert all(colors[i]==colors[i%2] for i in range(s))
                pp=find(d-1)
                assert pp
                tally[4]+=1
            else:
                tally[s-2*d]+=1
    print("arc differences",sorted(tally.items()))
    # Attach alternating ports by long private paths to two different
    # vertices of a much larger cycle. All ordinary pairs are blocked.
    for s in (6,10,14,18):
        g=nx.cycle_graph(s)
        rim=list(range(s,s+16*s))
        nx.add_cycle(g,rim)
        for i in range(s):
            nx.add_path(g,[i]+list(range(17*s+4*i,17*s+4*i+4))+[rim[i%2]])
        assert nx.is_biconnected(g)
        r=set(g)-set(range(s))
        assert nx.is_connected(g.subgraph(r))
        bad=set()
        for z in r:
            reach=giant(g,set(range(s))|{z})
            assert reach
            blocked=[i for i in range(s) if not set(g[i])&reach]
            bad.update(combinations(blocked,2))
        assert bad=={(i,j) for i,j in combinations(range(s),2) if (i-j)%2==0}
        # Test vertex flow from the two ports into a pair of exits.
        for d in (s//2-1,s//2-2):
            h=nx.DiGraph(g.subgraph(r))
            for j,i in enumerate([0,d]):
                h.add_edge("start",i)
                h.add_edge(i,17*s+4*i)
                h.add_edge(rim[3+2*j],"end")
            assert nx.node_connectivity(h,"start","end")==1+(s-2*d==4)
    print("alternating lengths with failed two-step and successful four-step exits",4)


def order(w,cnt):
    def cost(path):
        return sum(w[i][j] for i,j in zip(path,path[1:]))
    v=list(range(len(w)))
    while True:
        group=4
        for a,x,y,b in permutations(v,4):
            c=(w[a][y]+w[y][b]-w[a][x]-w[x][b])%4
            group=gcd(group,c)
            if group==1:
                break
        # Greedy search anew on unused letters.
        left=v[:]
        packed=[]
        reach={0:()}
        while len(reach)<4//group:
            pick=None
            for a,x,y,b in permutations(left,4):
                c=(w[a][y]+w[y][b]-w[a][x]-w[x][b])%4
                if any((z+c)%4 not in reach for z in reach):
                    pick=a,x,y,b
                    break
            if pick is None:
                break
            add={(z+c)%4:word+(len(packed),) for z,word in reach.items()}
            reach.update(add)
            packed.append(pick)
            left=[i for i in left if i not in pick]
        if len(reach)==4//group:
            break
        assert packed
        cnt["failed stages"]+=1
        v=left
    assert len(left)>=12
    first=[i for a,x,y,b in packed for i in (a,x,b)]
    first+=left[:12-len(first)]
    gap=(-cost(first+[first[0]]))%4
    for k in reach[gap]:
        first[3*k+1]=packed[k][2]
    assert len(set(first))==len(first)==12
    assert cost(first+[first[0]])%4==0
    cnt["orders"]+=1
    cnt["edits"]+=len(reach[gap])
    return first


def directed():
    cnt=Counter()
    for k in range(16):
        for modulus in (1,2,4):
            p=[rng.randrange(4) for _ in range(24)]
            w=[[(p[i]-p[j]+k+modulus*rng.randrange(4))%4
                for j in range(24)] for i in range(24)]
            if k%2:
                w[0][2]=(w[0][2]+1)%4
            order(w,cnt)
    assert cnt["failed stages"] and cnt["edits"]
    print("directed ordering",sorted(cnt.items()))


def literal():
    cnt=Counter()
    for steps in [(1,),(2,),(4,),(1,2,4)]:
        # Finite synthetic assembly with scaled lengths and actual arcs.
        # This examines disjointness, ordering and arithmetic, not expansion.
        target=1<<14
        join=4
        chains=[]
        price=[]
        edges=set()
        next_vertex=0
        def path(a,b,c):
            nonlocal next_vertex
            v=[a]+list(range(next_vertex,next_vertex+c-1))+[b]
            next_vertex+=c-1
            for i,j in zip(v,v[1:]):
                k=min(i,j),max(i,j)
                assert i!=j and k not in edges
                edges.add(k)
            return v
        for j in range(24):
            chain=[]
            start=next_vertex
            next_vertex+=1
            base=0
            while base<target/12-8*join:
                gain=rng.choice(steps)
                a,b=next_vertex,next_vertex+1
                next_vertex+=2
                c=2 if gain==2 else 1
                link=path(start,a,1)
                chain.append((link,path(a,b,c),path(a,b,c+gain),gain))
                start=b
                base+=1+c
            chains.append(chain)
            price.append(base)
        con={(i,j):path(chains[i][-1][1][-1],chains[j][0][0][0],
                        rng.randint(1,join)) for i,j in permutations(range(24),2)}
        w=[[0 if i==j else price[i]+len(con[i,j])-1 for j in range(24)]
           for i in range(24)]
        seq=order(w,cnt)
        route=list(zip(seq,seq[1:]+seq[:1]))
        deficit=target-sum(w[x][y] for x,y in route)
        assert 0<=deficit<=12*8*join and deficit%4==0
        groups=[]
        for v in (1,2,4):
            size=4//v
            at=[(seq[0],k) for k,(_,_,_,d) in enumerate(chains[seq[0]]) if d==v]
            groups.extend(at[i:i+size] for i in range(0,len(at)-size+1,size))
        assert len(groups)*4>=deficit
        exact=set(sum(groups[:deficit//4],[]))
        selected={(x,k) for x in seq for k in range(len(chains[x]))}
        cnt["simultaneous switches"]+=len(selected)
        for run in range(6):
            use=exact if not run else {z for z in sorted(selected) if rng.getrandbits(1)}
            cycle=[]
            gain=0
            for x,y in route:
                for k,(link,lo,hi,d) in enumerate(chains[x]):
                    picked=hi if (x,k) in use else lo
                    gain+=len(picked)-len(lo)
                    cycle+=link[:-1]+picked[:-1]
                cycle+=con[x,y][:-1]
            assert len(set(cycle))==len(cycle)==target-deficit+gain
            assert all((min(i,j),max(i,j)) in edges
                       for i,j in zip(cycle,cycle[1:]+cycle[:1]))
            if not run:
                assert len(cycle)==target
            cnt["cycles"]+=1
    print("physical chain tests",sorted(cnt.items()))


if __name__=="__main__":
    assert 2**(147+249)>3**249
    damaged()
    blocker_cases()
    directed()
    literal()
