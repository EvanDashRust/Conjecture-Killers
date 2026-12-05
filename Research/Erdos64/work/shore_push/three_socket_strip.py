"""Exact cycles in the three open rails exposed by adjacent-port peeling."""
from itertools import combinations, permutations

RAILS = ((0, 1), (0, 2), (1, 2))


def graph(word):
    adj = [set() for _ in range(2*len(word))]
    last = {}
    for j, symbol in enumerate(word):
        edge = (2*j, 2*j+1)
        for a,b in (edge, edge[::-1]):
            adj[a].add(b)
        for v,r in zip(edge, RAILS[symbol]):
            if r in last:
                u = last[r]
                adj[u].add(v)
                adj[v].add(u)
            last[r] = v
    return tuple(tuple(sorted(v)) for v in adj)


def dyadic(adj):
    def walk(s, v, path, seen):
        for w in adj[v]:
            if w == s and len(path) >= 4 and len(path) & (len(path)-1) == 0:
                return tuple(path)
            if w > s and not (seen >> w & 1):
                path.append(w)
                out = walk(s, w, path, seen | (1 << w))
                path.pop()
                if out:
                    return out
        return None
    return next((p for s in range(len(adj)) if (p := walk(s, s, [s], 1 << s))), None)


def search(limit):
    words = [()]
    for n in range(1, limit+1):
        next_words = []
        for w in words:
            # A bijection of three rail pairs is a bijection of the three rails.
            for s in range(min(2, max(w, default=-1)+1)+1):
                q = w + (s,)
                if not dyadic(graph(q)):
                    next_words.append(q)
        print(n, len(next_words), ' '.join(''.join(map(str,w)) for w in next_words[:6]))
        if not next_words:
            break
        words = next_words


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('limit', type=int, nargs='?', default=16)
    search(parser.parse_args().limit)
