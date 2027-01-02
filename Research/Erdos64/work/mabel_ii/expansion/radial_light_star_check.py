"""Finite projection and timing tests for the ordinary light-star extension."""
from fractions import Fraction as F
from itertools import combinations
import random

import networkx as nx
rng = random.Random(202701021137)


def visibility_tests():
    count = 0
    for G in nx.graph_atlas_g():
        if len(G)<4 or min(dict(G.degree()).values())<3 or nx.node_connectivity(G)<3:
            continue
        for i,j in G.edges:
            a,b = sorted((i,j))
            # Site and edge projections from physical subdivisions.
            H = G.copy()
            H.remove_edge(a,b)
            H.add_edges_from([(a,"w"),("w",b)])
            for loss in (a,"w"):
                K = H.subgraph(set(H) - {loss})
                active = set(G)-{loss}
                for c in K:
                    survivors = active - {c}
                    J = K.subgraph(set(K)-{c})
                    assert survivors <= nx.node_connected_component(J,next(iter(survivors)))
                    count += 1
            break
    return count


def rail_locations():
    checks = 0
    for L in range(6,30):
        for _ in range(40):
            contacts = sorted(set([0,L]+[rng.randrange(L+1) for _ in range(6)]))
            q,r=max(zip(contacts,contacts[1:]),key=lambda pair:pair[1]-pair[0])
            assert (r-q)*(len(contacts)-1)>=L
            a,b=sorted(rng.sample(range(0,L+1),2))
            largest=max(v-u for u,v in zip([q]+sorted(i for i in (a,b) if q<i<r),
                                            sorted(i for i in (a,b) if q<i<r)+[r]))
            assert largest*3>=r-q
            checks+=1
    return checks


def exponents():
    count=0
    for i,j in [(i,j) for i in range(1,10) for j in range(1,10)]:
        t=(400+i*j-1)//(i*j)
        theta=F(1,2000*t)
        m=1-18*t*theta
        B=m-4*theta
        L=B-8*theta
        h=B-2*theta
        d=h-3*theta
        assert 3*theta+L<=d
        assert h-theta>d
        assert L-theta>m-18*theta
        assert m>F(9,10)
        count+=1
    return count


if __name__ == "__main__":
    print("PASS  mixed losses=%d  cycle subarcs=%d  scales=%d" %
          (visibility_tests(),rail_locations(),exponents()))
