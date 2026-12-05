"""Exact prefix return sets across three open sockets, with one bypass per slice."""
from functools import lru_cache
from itertools import combinations, permutations

from check_primitive_torso import BASE, find_cycle, sites, unpack
from serial_turn_check import routes

PAIRS = ((0,1),(0,2),(1,2))


def mask(lengths):
    return sum(1 << k for k in set(lengths))


@lru_cache(maxsize=None)
def sums(x, y, cutoff):
    out = 0
    while x:
        low = x & -x
        out |= y << (low.bit_length()-1)
        x -= low
    return out & cutoff


def tiles(charges, max_order=10):
    # left turn, right turn, four cross menus, total of two disjoint passages.
    # The one-edge rung has the same two sites as left and right tips.
    entries = {(2,2,(1,2,2,1),1): ('rung',)}
    for n in range(6,max_order+1,2):
        for token in (BASE/f'cub{n:02}.g6').read_bytes().splitlines():
            g = unpack(token)
            for a,b in combinations(range(n),2):
                if not (g[a] >> b & 1):
                    continue
                banned = (1 << a) | (1 << b)
                if find_cycle(g,banned):
                    continue
                for u,v in ((a,b),(b,a)):
                    for left in permutations(sites(g[u] & ~banned)):
                        for right in permutations(sites(g[v] & ~banned)):
                            paths = [routes(g,i,j,banned) for i in left for j in right]
                            if not all(paths):
                                continue
                            d=[min(z[1] for z in p) for p in paths]
                            f=[max(z[1] for z in p) for p in paths]
                            m,q=sorted([d[0]+d[3],d[1]+d[2]])
                            e=max(f[0]+f[3],f[1]+f[2])-2*m-2
                            if charges is not None and (e not in charges or q>e+2):
                                continue
                            turn = [mask(z[1] for z in routes(g,*side,banned))
                                    for side in (left,right)]
                            through=mask(i+j for x,y in ((0,3),(1,2))
                                         for p,i in paths[x] for t,j in paths[y] if not p&t)
                            key=(*turn,tuple(mask(z[1] for z in p) for p in paths),through)
                            entries.setdefault(key,(token.decode(),u,v,left,right))
    return entries


def transition(returns, tile, cap, powers):
    # The selected pair is the first two sockets; the third bypasses the cell.
    old, x, y = returns
    left,right,cross,through = tile
    if sums(old,left,cap) << 2 & powers:
        return None
    same=(right | (sums(old,through,cap) << 2)) & cap
    far0=((sums(x,cross[0],cap) | sums(y,cross[2],cap)) << 1) & cap
    far1=((sums(x,cross[1],cap) | sums(y,cross[3],cap)) << 1) & cap
    return tuple(sorted((same,far0,far1)))


def search(bound=16, max_depth=30, charges=(2,4,6), max_order=10):
    cap=(1 << (bound+1))-1
    powers=mask(2**k for k in range(2,bound.bit_length()))
    catalog=tiles(charges,max_order)
    states={(0,0,0)}
    levels=set()
    print('bound',bound,'charges',charges,'oriented physical profiles',len(catalog))
    for depth in range(1,max_depth+1):
        nxt=set()
        for s in states:
            for perm in set(permutations(s)):  # every pair permutation is induced on three sockets
                for tile in catalog:
                    t=transition(perm,tile,cap,powers)
                    if t is not None:
                        nxt.add(t)
        print(depth,len(nxt),flush=True)
        if not nxt:
            return
        key=frozenset(nxt)
        if key in levels:
            print('repeated nonempty reachability level; bounded-length avoidance can persist')
            return
        levels.add(key)
        states=nxt


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--bound',type=int,default=16)
    p.add_argument('--depth',type=int,default=30)
    p.add_argument('--charges',nargs='*',type=int,default=[2,4,6])
    p.add_argument('--all-cells',action='store_true')
    p.add_argument('--max-cell',type=int,default=8,help='maximum number of physical sites in one cell')
    args=p.parse_args()
    search(args.bound,args.depth,None if args.all_cells else tuple(args.charges),args.max_cell+2)
