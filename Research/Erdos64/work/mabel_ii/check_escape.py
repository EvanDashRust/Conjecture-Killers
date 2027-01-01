"""Direct endpoint tests, links with damage, and occurrence-preserving preorder cuts."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random

import networkx as nx


rng=Random(64987)


def paths_from(g,block,x):
    """For each internal site and exit, one witnessed actual path."""
    options={i:{} for i in block}
    def go(current,inside):
        for j in g[current[-1]]:
            if j in current:
                continue
            if j in block:
                go(current+[j],inside|{j})
            elif inside:
                for i in inside:
                    if j not in options[i]:
                        options[i][j]=current+[j]
    go([x],set())
    return options


def arms():
    cnt=Counter()
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<3 or not nx.is_biconnected(g):
            continue
        cnt["graphs"]+=1
        out={i:set(g[i]) for i in g}
        for size in range(1,n-1):
            for verts in combinations(g,size):
                w=set(verts)
                if not nx.is_connected(g.subgraph(w)):
                    continue
                exits=set.union(*(out[i] for i in w))-w
                option={x:paths_from(g,w,x) for x in sorted(exits)}
                assert len(exits)>=2
                for x in sorted(exits):
                    for i in w:
                        assert option[x][i]
                        cnt["sole anchor"]+=1
                for x,y in combinations(sorted(exits),2):
                    for i in w:
                        cnt["two anchors"]+=1
                        if y in option[x][i]:
                            assert x in option[y][i]
                        else:
                            common=set(option[x][i])&set(option[y][i])
                            assert common
                            z=min(common)
                            p=option[x][i][z]
                            r=option[y][i][z]
                            assert p[0]!=r[0] and p[-1]==r[-1]==z
                            assert z not in {x,y}
                            assert len(p)==len(set(p)) and len(r)==len(set(r))
                            assert set(p[1:-1]+r[1:-1])<=w
                            cnt["same external label"]+=1
    assert cnt["same external label"]
    print("literal exits",sorted(cnt.items()))


def contact_pieces():
    cnt=Counter()
    for n in range(3,9):
        for k in range(3,11):
            # Actual cycle passage on one arm of a hanging component.
            # Its far end goes to an outside label. An arbitrary H=k
            # can be generated using k-1 disjoint unit changes.
            g=nx.path_graph(n)
            on=n//2
            v=n
            last=on
            tip=[]
            for _ in range(k-1):
                x,y,z=v,v+1,v+2
                v+=3
                g.add_edge(last,x)
                nx.add_cycle(g,[x,y,z])
                tip.append((x,y,z))
                last=z
            q=v
            g.add_edge(last,q)
            w=set(g)-{0,n-1,q}
            assert nx.is_connected(g.subgraph(w))
            for start in (0,n-1):
                reaches=set()
                approach=(list(range(on+1)) if start==0 else list(range(n-1,on-1,-1)))
                for state in range(1<<(k-1)):
                    path=approach[:]
                    for j,(a,b,c) in enumerate(tip):
                        path+=[a,b,c] if (state>>j)&1 else [a,c]
                    path.append(q)
                    assert nx.is_simple_path(g,path) and set(path[1:-1])<=w
                    reaches.add((len(path)-1)%k)
                    cnt["paths"]+=1
                assert len(reaches)==k
                cnt["full residue menus"]+=1
    print("through choices at both ends",sorted(cnt.items()))


def windows():
    cnt=Counter()
    for _ in range(750):
        # Build the actual expanded object with disjoint open interiors.
        m=rng.randint(7,33)
        sk=nx.cycle_graph(m)
        for a,b in combinations(range(m),2):
            if rng.randrange(7)==0:
                sk.add_edge(a,b)
        g=nx.Graph()
        g.add_nodes_from(sk)
        old=set()
        link={}
        for a,b in sorted(sk.edges):
            u=rng.randint(2,8)
            interior=list(range(len(g),len(g)+u))
            g.add_edges_from(zip([a]+interior,interior+[b]))
            if u>=4 and rng.randrange(2):
                g.add_edge(interior[0],interior[-1])
            link[a,b]=interior
            if rng.randrange(3)==0:
                old.add(rng.choice(interior))
        # Hanging groups, actual exceptional hubs and repeated endpoints.
        hung={}
        for x in sk:
            count=rng.randrange(5)
            hung[x]=list(range(len(g),len(g)+count))
            if count:
                nx.add_path(g,[x]+hung[x])
        hubs=set(range(len(g),len(g)+rng.randint(1,5)))
        vset=list(g)
        for q in sorted(hubs):
            g.add_edges_from((q,i) for i in rng.sample(vset,rng.randint(1,len(vset))))
        old.update(i for i in g if g.degree(i)<3)
        old.update(rng.sample(vset,rng.randrange(6)))
        exceptional=set(rng.sample(list(sk),rng.randrange(4)))|hubs
        damaged={e for e,v in link.items() if set(v)&old and not set(e)&exceptional}
        assert len(damaged)<=len(old)
        core=sk.copy()
        core.remove_nodes_from(exceptional-set(hubs))
        core.remove_edges_from(damaged)
        # Preorder units. An appended chain is one unit and cannot split.
        order=[]
        anc={}
        def walk(x,stack):
            anc[x]=set(stack)
            order.append(x)
            for y in core[x]:
                if y not in anc:
                    walk(y,stack+[x])
        for x in core:
            if x not in anc:
                walk(x,[])
        additions=defaultdict(list)
        ignored={}
        for (a,b),v in link.items():
            live={a,b}-exceptional
            if len(live)==2 and (a,b) in damaged:
                owner,other=(a,b) if rng.randrange(2) else (b,a)
                ignored[v[0]]=other
            elif live:
                owner=max(live,key=lambda x:len(anc[x]))
                assert live-{owner}<=anc[owner]
            else:
                owner=None
            additions[owner].append(v)
        for x,v in hung.items():
            if v:
                additions[x if x in anc else None].append(v)
        units=[]
        def post(x):
            for block in additions[x]:
                if x is None:
                    upper=[]
                else:
                    upper=sorted(anc[x]|{x})
                for i,v in enumerate(block):
                    anc[v]=set(upper+block[:i])
                units.append(block)
        for i,x in enumerate(order):
            units.append([x])
            # Preorder augmented with additional children before the old children.
            post(x)
        post(None)
        assert set(anc)|exceptional==set(g)
        assert sum(map(len,units))==len(g)-len(exceptional)
        for a,b in g.edges:
            if a not in exceptional and b not in exceptional:
                if a not in anc[b] and b not in anc[a]:
                    assert any((x==a and b in key or x==b and a in key)
                               for key,block in link.items() if key in damaged for x in block)
        size=rng.randint(5,37)
        chunks=[]
        for block in units:
            if not chunks or len(chunks[-1])>=size:
                chunks.append([])
            chunks[-1].extend(block)
        add=set()
        result=[]
        height=max(len(a)+1 for a in anc.values())
        for c in chunks:
            more={ignored[i] for i in c if i in ignored}
            extra=exceptional|anc[c[0]]|more
            this=set(c)|extra
            add.update(extra)
            result.append((this,set(c)&anc[c[-1]]))
        counts=Counter(z for bag,_ in result for z in bag)
        assert set(counts)==set(g)
        total=0
        for bag,back in result:
            marks=bag&(add|back|old)
            total+=len(marks)
            for v in bag-marks:
                assert counts[v]==1 and set(g[v])<=bag
                cnt["intact stars"]+=1
        overhead=len(chunks)*(len(exceptional)+height)
        assert sum(counts.values())<=len(g)+len(damaged)+overhead
        assert total<=len(old)+2*len(damaged)+3*overhead
        cnt["charged links"]+=len(damaged)
        cnt["bags"]+=len(chunks)
        cnt["graphs"]+=1
    print("preorder with one endpoint charged",sorted(cnt.items()))


def price_collisions():
    cnt=Counter()
    for _ in range(10000):
        b=1<<rng.randint(1,6)
        delta=8*b
        n=rng.randint(2,4*b+2)
        a=[(i,1<<rng.randrange(b.bit_length())) for i in range(n)]
        # Permit a matching of conflicts, all within a block of b edges.
        block={}
        for t in range(0,n,b):
            chosen=list(range(t,min(t+b,n)))
            rng.shuffle(chosen)
            for x,y in zip(chosen[::2],chosen[1::2]):
                block[x]=y
                block[y]=x
        served=[]
        buckets={}
        for i,v in a:
            zs=(i+v,i-v+delta)
            if any(j!=block.get(i) for z in zs for j in buckets.get(z,())):
                continue
            served.append((i,v))
            for z in zs:
                buckets.setdefault(z,[]).append(i)
        for z,indices in buckets.items():
            if len(indices)>1:
                x,y=sorted(indices)
                assert block[x]==y and (y-x+a[x][1]+a[y][1]) in (2*a[x][1],2*a[y][1])
                cnt["paired collisions"]+=1
        assert 2*len(buckets)>=3*len(served)
        assert max(buckets)<=n+delta
        cnt["served sites"]+=len(served)
    print("two-image counts",sorted(cnt.items()))


if __name__=="__main__":
    arms()
    contact_pieces()
    windows()
    price_collisions()
