"""Four physical sockets on a Hamiltonian rim. Deterministic exact small-host test."""
from itertools import combinations

import argparse


def path_masks(adj, s, t):
    def visit(v, used):
        if v == t:
            yield used
            return
        for w in adj[v]:
            if not (used >> w & 1):
                yield from visit(w, used | 1 << w)
    return tuple(visit(s, 1 << s))


def has_dyadic(adj):
    for s in range(len(adj)):
        def visit(v, used, length):
            for w in adj[v]:
                if w == s and length >= 4 and length & (length - 1) == 0:
                    return True
                if w > s and not (used >> w & 1) and visit(w, used | 1 << w, length + 1):
                    return True
            return False
        if visit(s, 1 << s, 1):
            return True
    return False


def profile(n, chords):
    adj = [{(v-1) % n, (v+1) % n} for v in range(n)]
    for a,b in chords:
        adj[a].add(b)
        adj[b].add(a)
    return score(adj)


def score(adj, require_clean=True):
    n = len(adj)
    if require_clean and has_dyadic(adj):
        return
    ports = [v for v in range(n) if len(adj[v]) == 2]
    assert len(ports) == 4 and all(len(x) in (2, 3) for x in adj)
    paths = {ij: path_masks(adj,*ij) for ij in combinations(ports,2)}
    menus = {ij: sorted({mask.bit_count()-1 for mask in vals}) for ij,vals in paths.items()}
    states = {}
    a,*rest = ports
    for b in rest:
        others = tuple(x for x in rest if x != b)
        p = a,b
        states[p,others] = sorted({(i.bit_count()-1,j.bit_count()-1)
                                   for i in paths[p] for j in paths[others] if i & j == 0})
    gross = sum(m[-1]-2*m[0]-1 for m in menus.values())
    full = max(max(s)-2*min(s)-2 for pairs in states.values() if pairs
               for s in [{i+j for i,j in pairs}])
    return gross,full,menus,states


def matchings(sites,n):
    if not sites:
        yield ()
        return
    a,*tail = sites
    for i,b in enumerate(tail):
        if b-a in (1,n-1):
            continue
        for rest in matchings(tail[:i]+tail[i+1:],n):
            yield ((a,b),)+rest


def scan(n):
    checked = clean = complete = 0
    for ports in combinations(range(n),4):
        if ports[0] != 0:  # rotate one labelled socket to the origin
            continue
        for chords in matchings([x for x in range(n) if x not in ports],n):
            checked += 1
            r = profile(n,chords)
            if r is None:
                continue
            clean += 1
            gross, full, menus, states = r
            if all(len(m) == m[-1]-m[0]+1 for m in menus.values()):
                complete += 1
                if gross > 0 and gross+full <= 0:
                    print("BREAK",n,chords,ports,gross,full,menus,states)
                    return True
    print("searched",n,"labelled candidates",checked,"clean",clean,"interval",complete)
    return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max", type=int, default=12)
    args = parser.parse_args()
    for n in range(6,args.max+1,2):
        if scan(n):
            break
