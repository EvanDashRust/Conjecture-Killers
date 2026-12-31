"""Synthetic finite controls for formal_track_edge.md. Requires NetworkX >= 3.
The two marked positions are not priced slots in the test. The certificate
checks the cut/track geometry, never the asymptotic ordinary count.
"""
from itertools import combinations, product
import networkx as nx


def edge(u,v):
    return (min(u,v),max(u,v))


def check():
    layouts = observations = true_marked = large = false_test = 0
    strata = [0,0]
    for g in nx.graph_atlas_g():
        if not 4<=len(g)<=7 or g.number_of_edges()>12:
            continue
        if nx.node_connectivity(g)<3:
            continue
        edges = [edge(*e) for e in g.edges()]
        circuits = [
            frozenset(edge(c[i-1], c[i]) for i in range(len(c)))
            for c in nx.simple_cycles(g)]
        for a,b in combinations(edges,2):
            if set(a)&set(b):
                continue
            h=g.copy()
            h.remove_edges_from((a,b))
            ab = [c-{a,b} for c in circuits if a in c and b in c]
            assert ab
            used = set().union(*ab)
            remaining = set(edges)-{a,b}
            assert len(remaining-used)<=1
            for v in remaining:
                raw=[c for c in circuits if not c&{a,b,v}]
                if any(len(c)==4 for c in raw):
                    continue
                layouts += 1
                # Removing the formal slot alone should not certify all new cycles.
                false_test += any(v in c and len(c)==4 for c in circuits if not c&{a,b})
                strata[int(v not in used)]+=1
                grouped = [set(),set()]
                for c in ab:
                    grouped[int(v in c)].add(len(c)-int(v in c))
                expected = grouped[0] | {n+w for n in grouped[1] for w in (1,2)}
                observed=set()
                for u,w in (b,b[::-1]):
                    for p in nx.all_simple_paths(h,a[0],u):
                        if a[1] in p or w in p:
                            continue
                        for q in nx.all_simple_paths(h,a[1],w):
                            if not set(p).isdisjoint(q):
                                continue
                            terms = {edge(*z) for path in (p,q) for z in zip(path,path[1:])}
                            observations += 1
                            if v in terms:
                                observed.update((len(terms),len(terms)+1))
                                true_marked += 1
                            else:
                                observed.add(len(terms))
                assert observed==expected
                t=max(expected)
                for c in circuits:
                    if not c&{a,b}:
                        assert len(c)+(v in c)<=7*t
                large=max(large,t)
    print("admissible bare remainders:",layouts)
    print("marker compatible / third cut:",strata)
    print("disjoint linkages:",observations,"using marker:",true_marked)
    print("cases adding a false four-cycle:",false_test,"largest tested total:",large)


def unequal():
    total=0
    for scale in range(1,6):
        D=32*scale
        l=D//2-5*scale
        for a,b,c in product(range(l,l+scale+1),repeat=3):
            for i,j,k in combinations(range(2*scale+1),3):
                for e in range(-scale,scale+1):
                    x=D//2-a-(j-i)+e
                    z=D-a-b-(j-i)-x
                    t=D-b-c-(k-j)-z
                    x2=D-a-c-(k-i)-t
                    assert min(x,z,t,x2)>0 and x2==x-2*e
                    total+=1
    print("three reflected spacers:",total)


def balanced():
    # Costs measured in units of the price scale, no physical claims.
    total=0
    for c in (1,2,4,8,16,32):
        # Density 1/c and normalized maximum at most 2.
        j=400*c*c
        for u in range(32*c+1):
            # Lower endpoint u/(16c), interval endpoints at +1/(4c),+3/(4c)
            assert j*(u+12)>=(j+1)*(u+4)
            for z in (1,2,9,73):
                d=1
                while d*16*c<z*j*(u+4):
                    d*=2
                assert d*16*c<=z*(3*j)*(u+12)
                total+=1
    print("balanced-cycle interval placements:",total)


if __name__=="__main__":
    check()
    unequal()
    balanced()
    print("PASS: finite graph geometry and arithmetic checks only")
