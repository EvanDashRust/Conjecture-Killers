"""Exact finite-state search for cubic graphs of bounded edge cutwidth.

A frontier stub is one required edge from an existing vertex to a future
vertex. A linear-forest profile records all vertex-disjoint path systems
through the processed graph that join some frontier stubs in pairs. Its
triples (i,j,k) describe the two stubs and the number of vertices used.
Only path lengths below the largest target need to be stored.
"""
import argparse
from collections import deque
from functools import lru_cache
from itertools import combinations, permutations
from time import perf_counter


def move(ports, forest, attach, forbidden):
    b = len(ports)
    maximum = max(forbidden)
    new = tuple(range(b, b+3-len(attach)))
    consumed = set(attach)
    free = [i for i in range(b) if i not in consumed]
    numbers = {v:i for i, v in enumerate(free + list(new))}
    mapping = {}
    original_colors = tuple(ports[i] for i in free) + (-1,)*len(new)
    colors = tuple(mapping.setdefault(c, len(mapping)) for c in original_colors)
    output = set()
    for system in forest:
        chosen = {v for i,j,_ in system for v in (i,j) if v in consumed}
        if len(chosen) > 2:
            continue
        resting, paths = [], []
        for i,j,sz in system:
            if i in consumed or j in consumed:
                paths.append((i,j,sz))
            else:
                resting.append((numbers[i],numbers[j],sz))
        if not chosen:
            output.add(tuple(resting))
        for fresh in combinations(new, 2-len(chosen)):
            if len(chosen) == 2 and len(paths) == 1:
                if paths[0][2]+1 in forbidden:
                    return None
                continue
            endpoints = list(fresh)
            length = 1
            for i,j,sz in paths:
                endpoints.append(i if j in chosen else j)
                length += sz
            if length >= maximum:
                continue
            i,j = sorted(numbers[x] for x in endpoints)
            output.add(tuple(sorted(resting+[(i,j,length)])))
    return colors, frozenset(output)


@lru_cache(maxsize=None)
def colors_and_maps(ports):
    """All permutations producing the lexicographically least parent pattern."""
    options = []
    best = None
    for order in permutations(range(len(ports))):
        labels = {}
        colors = tuple(labels.setdefault(ports[i],len(labels)) for i in order)
        if best is None or colors < best:
            best = colors
            options = []
        if colors == best:
            inverse = [0]*len(ports)
            for j,i in enumerate(order):
                inverse[i] = j
            options.append(tuple(inverse))
    return best, options


def canonical(ports, forest):
    colors, maps = colors_and_maps(ports)
    best = None
    for inv in maps:
        renamed = tuple(sorted(tuple(sorted((min(inv[a],inv[b]),max(inv[a],inv[b]),d)
                                            for a,b,d in system)) for system in forest))
        if best is None or renamed < best:
            best = renamed
    return colors, frozenset(best)


def search(width, forbidden, limit, subsume=True):
    initial = (), frozenset([()])
    queue = deque([(initial,0)])
    known = {initial}
    minima = {}
    steps = 0
    deadline = perf_counter()
    while queue:
        (ports,forest),depth = queue.popleft()
        if perf_counter() > deadline + 30:
            print('processed',steps,'known',len(known),'queue',len(queue),'depth',depth,flush=True)
            deadline = perf_counter()
        steps += 1
        if steps > limit:
            return 'limit',steps,depth
        for count in range(4):
            if len(ports)+3-2*count > width:
                continue
            for take in combinations(range(len(ports)),count):
                if len({ports[i] for i in take}) != count:
                    continue
                updated = move(ports,forest,take,forbidden)
                if updated is None:
                    continue
                if not updated[0]:
                    return 'found',steps,depth+1
                if subsume and any(s <= updated[1] for s in minima.get(updated[0],())):
                    continue
                state = canonical(*updated)
                if state in known:
                    continue
                if subsume:
                    options = minima.setdefault(state[0],[])
                    if any(s <= state[1] for s in options):
                        continue
                    minima[state[0]] = [s for s in options if not state[1] < s] + [state[1]]
                known.add(state)
                queue.append((state,depth+1))
    return 'exhausted',steps,len(known)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('width',type=int)
    parser.add_argument('targets',nargs='+',type=int)
    parser.add_argument('--limit',type=int,default=100000)
    parser.add_argument('--no-subsumption',action='store_true')
    args = parser.parse_args()
    print(search(args.width,set(args.targets),args.limit,not args.no_subsumption))
