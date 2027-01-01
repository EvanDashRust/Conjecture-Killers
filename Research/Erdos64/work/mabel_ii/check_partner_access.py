"""Independent finite checks for marked_access, section_access, many_partners.

Test path-difference costs, distances of actual cycles under arbitrary
designations, and nested unequal shifts in a binary comparison tree.
"""
from itertools import combinations, product
from random import Random
from fractions import Fraction
from collections import Counter
import networkx as nx


def key(a,b):
    return min(a,b),max(a,b)


def path(row):
    return frozenset(key(a,b) for a,b in zip(row,row[1:]))


def cycles(g):
    return [path(c+c[:1]) for c in nx.simple_cycles(g)]


def pairing():
    rand=Random(7327513)
    count=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_biconnected(g):
            continue
        es=list(g.edges)
        lengths={e:rand.randrange(1,99) for e in es}
        rows=cycles(g)
        bills={c:sum(lengths[e] for e in c) for c in rows}
        distance={e:{e:0} for e in es}
        for c,r in bills.items():
            for e in c:
                for f in c-{e}:
                    distance[e][f]=min(distance[e].get(f,r),r)
        for e in es:
            assert len(distance[e])==len(es)
            for f,h in combinations(es,2):
                assert distance[f][h]<=distance[e][f]+distance[e][h]
                count["triangle"]+=1
        for _ in range(3):
            q=rand.randrange(1,4)
            F=set(rand.sample(es,rand.randrange(2,len(es)+1)))
            color={e:rand.randrange(q) for e in F}
            ordered={e:sorted((distance[e][f],f) for f in F-{e}) for e in es}
            for e in es:
                removed=set()
                for w,f in ordered[e]:
                    choice=min(r for c,r in bills.items()
                               if e in c and (c & F)-{e}-removed)
                    assert choice==w
                    removed.add(f)
                    count["extra"]+=1
            for i in range(1,len(F)):
                s=max(ordered[e][i-1][0] for e in F)
                unpaired=set(F)
                for e,f in combinations(sorted(F),2):
                    if (color[e]==color[f] and e in unpaired and f in unpaired
                            and distance[e][f]<=2*s):
                        unpaired-={e,f}
                for e in F:
                    near=[f for f in unpaired-{e} if distance[e][f]<=s]
                    assert len(near)==len(set(color[f] for f in near))
                assert i*len(unpaired)<=q*len(F)
                count["pairs"]+=1
        count["graphs"]+=1
    # Pairwise contact below a common bound does not lift to a triple.
    star=nx.wheel_graph(10)
    F={key(0,v) for v in range(1,10)}
    cs=cycles(star)
    for a,b in combinations(F,2):
        assert any({a,b}<=c and len(c)<=6 for c in cs)
    assert max(len(F&c) for c in cs)==2
    print("Atlas blocks",count["graphs"],"cycle metric tests",count["triangle"],
          "exception lists",count["extra"],"pairings",count["pairs"])
    print("Wheel: 36 cheap pairs, 0 triple cycles")


def symmetric():
    tested=0
    rand=Random(191472)
    # Assign true intervals, keeping only those for which each cycle
    # has strictly negative signed excess. They need not be graph menus.
    for g in nx.graph_atlas_g():
        if not (3<=len(g)<=6 and nx.is_biconnected(g)):
            continue
        C=cycles(g)
        for _ in range(3):
            row={e:(d:=rand.randrange(2,12),2*d+rand.randrange(-8,4))
                 for e in g.edges}
            row={e:(a,max(a,b)) for e,(a,b) in row.items()}
            signed=lambda e:row[e][1]-2*row[e][0]
            # Lower an offending interval to a singleton. If needed
            # remove the remaining positive ones, so the process stops.
            for cycle in C:
                if sum(map(signed,cycle))>=0:
                    for e in cycle:
                        a=row[e][0]
                        row[e]=(a,a)
            exc=set(rand.sample(list(g.edges),rand.randrange(g.size())))
            cost={e:max(0,row[e][0]-signed(e)) for e in row}
            allowance=max([0]+[cost[e] for e in set(g.edges)-exc])
            for a,b in combinations(g.nodes,2):
                paths=[path(P) for P in nx.all_simple_paths(g,a,b)]
                for P,Q in combinations(paths,2):
                    D=P^Q
                    assert all(sum(v in e for e in D)%2==0 for v in g)
                    assert sum(map(signed,D))<0
                    total=sum(row[e][0] for e in D)
                    diff=abs(sum(row[e][0] for e in P)-sum(row[e][0] for e in Q))
                    assert diff<=total<=allowance*len(D-exc)+sum(cost[e] for e in D&exc)
                    tested+=1
    print("Signed differences with exceptional edges",tested)


def shifted():
    rand=Random(608713)
    count=Counter()
    # On each step code the exterior advance and a genuine arithmetic
    # opportunity on one branch. No inference of physical full stars.
    def build(h,base):
        if h==0:
            return {x+base for x in rand.sample(range(1,25),5)}, []
        children=[]
        for _ in range(1+(rand.randrange(5)!=0)):
            v=base+rand.randrange(1,6)
            A,sons=build(h-1,v)
            if children:
                B=children[0][1]
                A={x for x in A if all(t & (t-1) for t in (x+y-2*base for y in B))}
                if not A:
                    continue
            children.append((v,A,sons))
        return set.union(*(A for v,A,s in children)),children
    def traverse(base,alive,tree,counts,mass,records):
        if not tree:
            for x,t in counts.items():
                for j in range(1,t+1):
                    records[x,j]+=mass
                    count["forced"]+=1
            count["rays"]+=1
        for k,(v,A,children) in enumerate(tree):
            new=alive&A
            paid=counts.copy()
            if len(tree)==2:
                other=tree[1-k][1]
                for x in new:
                    if x not in other:
                        paid[x]+=1
                    # A reflected partner on this one branch forces
                    # x absent on the other one. Test all partners.
                    for y in new:
                        z=x+y-2*base
                        if z>=4 and not (z & (z-1)):
                            assert x not in other
                            count["hits"]+=1
            traverse(v,new,children,paid,mass/len(tree),records)
    for _ in range(450):
        A,tree=build(8,0)
        # Passing the parent's actual menu to the next level includes
        # the effect of any prices already removed on a higher branch.
        records=Counter()
        traverse(0,A,tree,Counter(),Fraction(1),records)
        for (x,j),mass in records.items():
            assert mass*(2**j)<=1
            count["tails"]+=1
    print("Unequal-shift rays",count["rays"],"reflections",count["hits"],
          "exact rational tails",count["tails"])


def spacing():
    count=0
    for eta in (Fraction(1,2),Fraction(1,3),Fraction(1,15)):
        for C in range(1,12):
            limit=(201+2*C)/eta
            for gap in range(1,210):
                for u,v in product((int(limit)-1,int(limit)+1,int(limit)+70),repeat=2):
                    if eta*(u+v)<=2*gap+2*C and min(u,v)>limit:
                        assert gap>100
                    count+=1
    print("Cutoff and spacing controls",count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pairing()
    symmetric()
    shifted()
    spacing()
