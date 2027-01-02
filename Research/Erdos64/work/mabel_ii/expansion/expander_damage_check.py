"""Finite controls for packed bisection losses.

The graph fixtures exercise support and parity calculations. They do not
assume the analytic price intervals. Run python -B expander_damage_check.py.
"""
from itertools import combinations,product
from random import Random

import networkx as nx


def certificate(g):
    residual=g.copy()
    chosen=nx.Graph()
    chosen.add_nodes_from(g)
    for _ in range(2):
        r=set(residual)
        todo=[]
        while r or todo:
            if not todo:
                todo.append(min(r))
                r.remove(todo[0])
            v=todo.pop()
            for x in list(residual[v]):
                if x in r:
                    r.remove(x)
                    todo.append(x)
                    chosen.add_edge(v,x)
                    residual.remove_edge(v,x)
    return chosen


def cycle_generators(vertices,edges):
    # Include two-edge cycles for true parallel incidences.
    tree=nx.Graph()
    tree.add_nodes_from(vertices)
    result=[]
    for i,(u,v) in enumerate(edges):
        if not nx.has_path(tree,u,v):
            tree.add_edge(u,v,num=i)
        else:
            path=nx.shortest_path(tree,u,v)
            result.append([i]+[tree[a][b]['num'] for a,b in zip(path,path[1:])])
    return result


def feasible(g, terminals, controlled):
    h=g.subgraph(set(g)-set(controlled))
    odd_end=[x for i in controlled for x in terminals[i]]
    return all(sum(x in comp for x in odd_end)%2==0
               for comp in nx.connected_components(h))


def check_gate(g,n,terminals):
    designated=set(x for pair in terminals for x in pair)
    keep=set(range(n))|designated
    torso=g.subgraph(keep).copy()
    for v in set(g)-keep:
        for x,y in combinations(g[v],2):
            torso.add_edge(x,y,w=v)
    c=certificate(torso)
    aux=nx.Graph()
    aux.add_nodes_from(g)
    for x,y in c.edges():
        w=torso[x][y].get('w')
        if w is None:
            aux.add_edge(x,y)
        else:
            aux.add_edges_from([(x,w),(y,w)])
    for i,(x,y) in enumerate(terminals):
        assert nx.has_path(aux.subgraph(set(aux)-{i}),x,y)

    # Keep every prescribed occurrence, including a possible parallel pair.
    edges=[(i,x) for i,pair in enumerate(terminals) for x in pair]
    used=set(edges)
    for x,y in aux.edges():
        if y<x:x,y=y,x
        if (x,y) not in used:
            edges.append((x,y))
    assert len(edges)<=14*n
    at=[{k for k,e in enumerate(edges) if i in e} for i in range(n)]
    generators=cycle_generators(g,edges)
    counts=[0]*n
    selections=set()
    for bits in product((False,True),repeat=len(generators)):
        chosen=set()
        for take,cyc in zip(bits,generators):
            if take: chosen.symmetric_difference_update(cyc)
        exact=tuple(i for i,seen in enumerate(at)
                    if chosen&seen=={2*i,2*i+1})
        for i in exact:counts[i]+=1
        selections.add(exact)
    for exact in selections:
        assert feasible(g,terminals,exact)
    assert all(counts[i]*2**len(at[i])>=2**len(generators)
               for i in range(n))
    return len(selections),not feasible(g,terminals,range(n))


def gates():
    rng=Random(18871)
    samples=unchecked=selections=0
    for _ in range(600):
        n=rng.randrange(2,6)
        c=rng.randrange(2,7)
        g=nx.Graph()
        g.add_nodes_from(range(n+c))
        for i in range(n):
            for v in rng.sample(range(n,n+c),rng.randint(1,min(c,3))):
                g.add_edge(i,v)
        terminals=[]
        for i in range(n):
            h=g.subgraph(set(g)-{i})
            choices=[(x,y) for x,y in combinations(g[i],2)
                     if nx.has_path(h,x,y)]
            if not choices:
                choices=[(x,x) for x in g[i]]
            terminals.append(rng.choice(choices))
        a,b=check_gate(g,n,terminals)
        samples+=1
        selections+=a
        unchecked+=b
    assert unchecked>0
    return samples,selections,unchecked

def optimum(g,terminals):
    # Minimum T-join cost by elementary pairing in the shortest metric.
    dist={x:nx.single_source_shortest_path_length(g,x) for x in terminals}
    memo={():0}
    def visit(row):
        if row not in memo:
            x=row[0]
            costs=[dist[x][row[i]]+visit(row[1:i]+row[i+1:])
                      for i in range(1,len(row)) if row[i] in dist[x]]
            memo[row]=min(costs,default=10**9)
        return memo[row]
    return visit(tuple(terminals))


def radii():
    rng=Random(7302)
    count=saved=0
    for n in range(2,6):
        for _ in range(15):
            g=nx.cycle_graph(60*n)
            centers=[60*i for i in range(n)]
            for j in range(2*n):
                x,y=rng.sample(centers,2)
                a=(x+rng.randint(17,23))%(60*n)
                b=(y-rng.randint(17,23))%(60*n)
                g.add_edge(a,b)
            for i in centers:
                # Add a path around the middle, legal only for
                # sufficiently small ball radii.
                w=rng.randint(5,9)
                bypass=[(i-w)%(60*n),(i,'left'),(i,'right'),i+w]
                nx.add_path(g,bypass)
            dist={x:nx.single_source_shortest_path_length(g,x) for x in centers}
            prev=None
            for d in range(10,2,-1):
                keep={v for v in g if all(dist[x][v]>=d for x in centers)}
                terminals=[(x+a)%(60*n) for x in centers for a in (-d,d)]
                y=g.subgraph(keep)
                now=optimum(y,terminals)
                M=now+2*n*d
                assert M<10**9
                if prev is not None:
                    m,j,old=prev
                    gain=j-optimum(y,old)
                    assert 0<=gain<=m-M
                    count+=1
                    saved+=gain>0
                prev=M,now,terminals
    return count,saved

def exchanges():
    rng=Random(84008)
    local=remote=0
    for _ in range(300):
        b=8
        starts=list(range(2*b,18*b,2*b))
        use=[]
        for v in starts:
            z=rng.choice([x for x in range(20*b) if abs(x-v)>=b])
            use.append(set(range(min(z,v),max(z,v))))
        total=0
        for mask in range(1<<len(use)):
            edges=set()
            for i,path in enumerate(use):
                if mask>>i&1: edges.symmetric_difference_update(path)
            total+=len(edges)
            local+=1
        assert total*2>=len(starts)*b*(1<<len(use))

        # Three red and three blue segments, with possible overlap
        # at a shared blue target or parallel arrows.
        adj=[(rng.randrange(3),rng.randrange(3,6)) for i in range(8)]
        sources=[i*2*b for i in range(8)]
        targets=[rng.randrange(3) for i in range(8)]
        for mask in range(1,1<<8):
            pts=[[] for _ in range(6)]
            for i,(x,y) in enumerate(adj):
                if mask>>i&1:
                    pts[x].append(sources[i])
                    pts[y].append(targets[i])
            if any(len(row)%2 for row in pts):continue
            deleted=0
            for row in pts:
                row.sort()
                deleted+=sum(y-x for x,y in zip(row[::2],row[1::2]))
            assert deleted>=b*mask.bit_count()
            remote+=1
    return local,remote


def budgets():
    from fractions import Fraction as Fr
    checks=0
    for u in (2,3,8,100,150000):
        mu=Fr(1,u)
        for r in (100*u, 101*u,100000000*u):
            b=100*r
            A=b*10**6*u
            delta=mu/(10**9*A)
            # Since ln(2n)>1/2, l/M <= 1/L <= delta/(50 A).
            per=delta/(50*A)
            E=4*per*A+delta*A+Fr(5*b,A)+5*b*(16*per+10*delta/(b-10*r))+5*b*per
            assert E<=mu/100
            assert Fr(2,2+mu)*(E+mu/100)<1
            checks+=1
    for j in range(4,250):
        for side in (0,1):
            # Both inward directions have room for a stellar hit
            # in step j with a mixed predecessor step.
            advances=[10**9+(7*i+j)%31 for i in range(j+4)]
            if side: advances.reverse()
            steps=[0]
            for w in advances:steps.append(steps[-1]+w)
            star=steps[j]+advances[j]-1
            start=steps[j-3]
            assert star-start<=4*max(advances)
            assert star-steps[j-1]>=10**9
            assert steps[-1]-star>=2*10**9
            checks+=1
    return checks


if __name__=='__main__':
    print('gate tests, realized patterns, need selection',gates())
    print('radius drops, strict improvements',radii())
    print('same-segment and colored edge subsets',exchanges())
    print('constants and adjusted end groups',budgets())
