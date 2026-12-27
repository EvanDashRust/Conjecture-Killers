"""Read clean_candidates output, certify further eliminations using even moments.

Each retained tuple is an ordered list of sites along a physical path.
Zero denotes the owner. Use one fixed free high contact at each site A or D.
"""
import sys
from itertools import combinations
from check_configurations import bits, configurations


def triples(s, alphabet):
    start = count = 0
    for i in range(len(s)-2):
        if i >= start and s[i] in alphabet and s[i+2] in alphabet:
            count += 1
            start = i+3
    return count


def routes(s):
    n = len(s)
    adj = {i: set() for i in range(n+1)}
    free = set()
    for i, c in enumerate(s, 1):
        if i > 1:
            adj[i].add(i-1)
            adj[i-1].add(i)
        if c in 'DV':
            adj[i].add(0)
            adj[0].add(i)
        if c in 'DA':
            free.add(i)
    for i in sorted(free):
        stack = [(i,)]
        while stack:
            path = stack.pop()
            if len(path) == 7:
                if i < path[-1] and path[-1] in free:
                    yield path
            else:
                stack.extend(path+(v,) for v in sorted(adj[path[-1]] - set(path)))


def certificate(realize, n, k):
    # Try all even subsets on k+1 sites first.
    for sites in combinations(range(1,n+1), k+1):
        masks = [bits(t) for j in range(0,k+2,2)
                 for t in combinations(sites,j)]
        if all(i in realize for i in masks):
            return masks
    # Seek a set with low moments zero by binary row operations.
    tests = [bits(t) for j in range(k) for t in combinations(range(1,n+1),j)]
    rows = {}
    for mask in sorted(realize, reverse=True):
        state = {mask}
        row = sum(1 << i for i,t in enumerate(tests) if mask & t == t)
        while row:
            i = row.bit_length()-1
            if i not in rows:
                rows[i] = row, state
                break
            rule, chosen = rows[i]
            row ^= rule
            state ^= chosen
        if not mask and not row:
            return sorted(state)
    return []


def check(s):
    n = len(s)
    r = n % 3
    m = triples(s,'DAV')
    f = max(triples(s,'DA'), m-2)
    if s.count('D') == 2:
        f = max(f, 1+triples(s,'A'))
        if n == 5 and s[2] in 'DA':
            f = max(f,2)
    ceiling = n//3 - (r==2) - f
    physical = sorted(routes(s))
    realize = configurations(physical)
    k = ceiling+1
    states = certificate(realize,n,k)
    if not states:
        if ceiling and not certificate(realize,n,ceiling):
            raise ValueError(('missing lower bound on g',s))
        return s,f,ceiling,m
    # Directly check the selected equations, independently of the search.
    if states.count(0) != 1 or len(states) != len(set(states)):
        raise ValueError('state repetition')
    for j in range(k):
        for t in combinations(range(1,n+1), j):
            mask = bits(t)
            if sum(x & mask == mask for x in states) % 2:
                raise ValueError('invalid moment')
    print('excluded',s,'f >=',f,'g >=',k)
    for x in states:
        if not x:
            continue
        ps = realize[x]
        if sum(map(len,ps)) != len(set().union(*map(set,ps))):
            raise ValueError('intersecting supports')
        if any(p not in physical for p in ps) or bits([a for p in ps for a in (p[0],p[-1])]) != x:
            raise ValueError('invalid paths')
        print(' ',*ps)


if __name__ == '__main__':
    remaining = []
    for row in sys.stdin:
        if row.startswith('#'):
            print(row.rstrip())
            continue
        result = check(row.strip())
        if result:
            remaining.append(result)
    print('remaining up to reversal: word, f, g, M')
    for item in remaining:
        print(*item)

