"""Literal optional detours, labels, order of cuts, and weighted trees.

These finite controls use preselected individual paths. They do not
instantiate the least-order comparison or the asymptotic routing theorem.
"""
from collections import Counter
from itertools import product
from random import Random
from math import ceil

import networkx as nx


rng=Random(3839937)
stats=Counter()


def actual_detours():
    for h in [3,5,6,7,9,10,12,14,15,18,21,24]:
        for _ in range(12):
            g=nx.Graph()
            cursor=0
            def isolated(size):
                nonlocal cursor
                a=list(range(cursor,cursor+size))
                g.add_nodes_from(a)
                cursor+=size
                return a
            def path(a,b,dist):
                out=[a]+isolated(dist-1)+[b]
                nx.add_path(g,out)
                return out
            legs=[]
            dest=[]
            phases=[]
            links=[]
            for j in range(rng.randint(2,6)):
                u,v,x,y,z=isolated(5)
                a=1<<rng.randrange(5)
                # Subdivide two separate links. Choose the same coordinate
                # residue but use opposite approaches at the two visits.
                i=rng.randrange(1,h)
                e=path(u,x,2*h)
                f=path(y,v,2*h)
                k=i+h*rng.randrange(2)
                p=e[:i]+path(e[i],z,a)[:-1]+path(z,f[k],a)[:-1]+f[k:]
                assert nx.is_simple_path(g,p)
                assert (len(p)-1-2*a)%h==0
                r=path(u,v,5*h)
                assert set(r)&set(p)=={u,v}
                # Both attachment sites may be interior points of R.
                phi1,phi2=[(h//2)*rng.randrange(2) if h%2==0 else 0 for _ in range(2)]
                start=h+phi1
                end=3*h+phi2
                direct=r[start:end+1]
                other=list(reversed(r[:start+1]))+p[1:-1]+list(reversed(r[end:]))
                assert other[0]==direct[0] and other[-1]==direct[-1]
                assert set(other)&set(direct)=={other[0],other[-1]}
                assert nx.is_simple_path(g,other)
                # Attachment arms can have opposite parity at two ends.
                left,right=isolated(2)
                before=path(left,direct[0],h+phi1)[:-1]
                after=path(direct[-1],right,h+phi2)[1:]
                pair=(before+direct+after,before+other+after)
                if rng.randrange(2):
                    pair=tuple(list(reversed(o)) for o in pair)
                legs.append(pair)
                dest.append(z)
                phases.append(2*a)
            # Further short choices on common, disjoint supports.
            for i in range(len(legs)):
                start=legs[i][0][-1]
                end=legs[(i+1)%len(legs)][0][0]
                links.append((path(start,end,h),path(start,end,2*h)))
            for state in product(range(2),repeat=len(legs)):
                short=rng.choices([0,1],k=len(legs))
                out=[]
                for j,(a,b) in enumerate(zip(state,short)):
                    out.extend(legs[j][a][:-1])
                    out.extend(links[j][b][:-1])
                assert len(out)==len(set(out)) and nx.is_simple_path(g,out)
                assert g.has_edge(out[-1],out[0])
                assert set(out)&set(dest)=={q for q,on in zip(dest,state) if on}
                assert len(out)%h==sum(c*v for c,v in zip(state,phases))%h
                stats["optional physical cycles"]+=1
                stats["three or more actual labels"]+=sum(state)>=3
            stats["families"]+=1


def signatures():
    for h in range(3,90):
        for p in range((h+1)//2,4*h+1):
            # Only one exterior label, one power and minimum possible
            # distinctness by taking the busiest coordinate classes.
            tallies=Counter(i%h for i in range(1,p))
            used=0
            for k,(_,f) in enumerate(tallies.most_common(),1):
                assert f<=ceil(p/h) and f*h<=3*p
                used+=f
                if 10*used>=p:
                    assert 30*k>=h
                    stats["signature thresholds"]+=1
                    break


def trees():
    for _ in range(620):
        n=rng.randint(60,320)
        b=rng.randint(4,20)
        tree=nx.Graph()
        tree.add_edges_from((i,rng.randrange(i)) for i in range(1,n))
        parents={v:u for u,v in nx.bfs_edges(tree,0)}
        order=list(nx.dfs_preorder_nodes(tree,0))
        y=[rng.randrange(32)**4 for _ in range(n)]
        chunks=[order[i:i+b] for i in range(0,n-b+1,b)]
        chunk=min(chunks,key=lambda a:sum(y[j] for j in a))
        assert sum(y[j] for j in chunk)*len(chunks)<=sum(y)
        c=set(chunk)
        tip=chunk[0]
        while tip in parents:
            tip=parents[tip]
            c.add(tip)
        assert nx.is_connected(tree.subgraph(c))
        for a in chunk:
            while a in parents:
                a=parents[a]
                assert a in c
        g=tree.subgraph(c).copy()
        while len(g)>b:
            g.remove_node(next(v for v in g if g.degree[v]==1))
        assert len(g)==b and nx.is_tree(g)
        stats["shallow tree charges"]+=1


def partition():
    # An independent loss group with arbitrary internal edges and a few
    # external sites. Repeat just its exterior. The other parts are literal
    # preorder blocks with a further set of paid one-end incidences.
    for _ in range(400):
        n=rng.randint(40,155)
        x=nx.Graph()
        x.add_edges_from((i,rng.randrange(i)) for i in range(1,n))
        order=list(nx.dfs_preorder_nodes(x,0))
        anc={i:set(nx.shortest_path(x,0,i)[:-1]) for i in x}
        for v in order[1:]:
            x.add_edge(v,rng.choice(sorted(anc[v])))
        height=max(len(a)+1 for a in anc.values())
        f=set(range(n,n+rng.randint(1,7)))
        u=set(range(n+len(f),n+len(f)+rng.randint(1,80)))
        nx.add_path(x,sorted(f|u))
        for v in u:
            target=rng.choice(sorted((u|f)-{v}))
            x.add_edge(v,target)
        for v in f:
            x.add_edges_from((v,i) for i in rng.sample(order,rng.randrange(n)))
        paid=[]
        for _ in range(rng.randrange(n//4)):
            a,b=rng.sample(order,2)
            x.add_edge(a,b)
            paid.append((a,b))
        old=set(rng.sample(sorted(x),rng.randrange(n)))
        size=rng.randint(7,31)
        children=[(u|f,set())]
        marked=set(f)
        for i in range(0,n,size):
            block=order[i:i+size]
            w=set(block)
            repeated=f|anc[block[0]]|{b for a,b in paid if a in w}
            marked.update(repeated)
            children.append((w|repeated,anc[block[-1]]&w))
        copies=Counter(a for nodes,_ in children for a in nodes)
        assert set(copies)==set(x)
        assert all(copies[v]==1 for v in u)
        z=0
        for nodes,back in children:
            marks=nodes&(marked|back|old)
            z+=len(marks)
            for v in nodes-marks:
                assert copies[v]==1 and set(x[v])<=nodes
                stats["full stars"]+=1
        overhead=len(children)*(len(f)+height)
        assert sum(copies.values())<=len(x)+len(paid)+overhead
        assert z<=len(old)+2*len(paid)+3*overhead
        stats["separate implicit losses"]+=len(u)
        stats["copies"]+=sum(copies.values())


if __name__=="__main__":
    actual_detours()
    signatures()
    trees()
    partition()
    for a,b in sorted(stats.items()):
        print(a,b)
