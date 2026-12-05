"""Search actual small cap graphs for the C5 boundary profile, retaining all physical routes."""
from itertools import combinations
from pathlib import Path
from check_primitive_torso import unpack,sites
from periodic_rung_blocks import paths,internal_dyadic


def admissible(l,pair):
    if pair=='uv':
        return l%4==3 or l==6
    return l%4 in (0,3) or l==5


def main():
    root=Path(__file__).resolve().parents[1]/'constructions'
    for n in range(3,10):
        count=0
        for rec in (root/f'graph{n}c.g6').read_bytes().splitlines():
            bits=unpack(rec)
            low=[i for i,x in enumerate(bits) if x.bit_count()<3]
            if len(low)>4 or sum(x.bit_count()<2 for x in bits)>3:
                continue
            adj=[set(sites(x)) for x in bits]
            if internal_dyadic(adj):
                continue
            count+=1
            for trip in combinations(range(n),3):
                rest=set(low)-set(trip)
                if len(rest)>1 or any(len(adj[x])<2 for x in rest):
                    continue
                for z in trip:
                    u,v=(x for x in trip if x!=z)
                    # A simple cycle may visit a named socket internally in
                    # either half. Three shared vertices can also create
                    # more than one crossing if counted as visits, but
                    # each switch of halves requires a different socket.
                    if all(all(admissible(l,kind) for l,_ in paths(adj,a,b))
                           for a,b,kind in ((u,v,'uv'),(z,u,'zu'),(z,v,'zv'))):
                        print('candidate',n,rec,z,u,v,adj,flush=True)
                        return
        print('order',n,'dyadic-free degree-filtered caps',count,flush=True)


if __name__=='__main__':
    main()
