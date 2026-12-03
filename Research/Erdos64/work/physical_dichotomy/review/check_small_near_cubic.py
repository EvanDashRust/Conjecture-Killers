"""Enumerate the two required simple graph degree patterns through order nine.

Only the Python standard library is used. No connectivity assumption is made.
For a single degree-two vertex, label it 0; all other vertex labels are free.
Every graph of the specified labeled degree sequence appears exactly once.
"""
from itertools import combinations
import json
from pathlib import Path


def has_eight(adj):
    """All simple paths from their least vertex, closed after seven steps."""
    if len(adj) < 8:
        return False
    for start in range(len(adj)):
        allowed = ~((1 << (start+1))-1)
        stack = [(start, 1<<start)]
        while stack:
            v,used = stack.pop()
            if used.bit_count() == 8:
                if adj[v] & (1<<start):
                    return True
                continue
            fresh = adj[v] & allowed & ~used
            while fresh:
                bit = fresh & -fresh
                fresh ^= bit
                stack.append((bit.bit_length()-1, used|bit))
    return False


def census(n, single_defect):
    degree = [3]*n
    if single_defect:
        degree[0] = 2
    total = four_free = avoid_both = 0
    # In a simple graph all degrees are <= n-1, and their sum is even.
    if max(degree) <= n-1 and sum(degree)%2 == 0:
        residual = degree.copy()
        adj = [0]*n

        def rows(v):
            nonlocal total,four_free,avoid_both
            if v == n:
                total += 1
                # Two distinct common neighbors of a pair give a simple C4.
                if any((adj[i]&adj[j]).bit_count() >= 2 for i in range(n) for j in range(i)):
                    return
                four_free += 1
                if not has_eight(adj):
                    avoid_both += 1
                return
            need = residual[v]
            eligible = [j for j in range(v+1,n) if residual[j] > 0]
            for neighbors in combinations(eligible,need):
                mask = 0
                for j in neighbors:
                    mask |= 1<<j
                    adj[j] |= 1<<v
                    residual[j] -= 1
                adj[v] |= mask
                # All remaining edges now lie among v+1,...,n-1.
                if all(residual[j] <= n-v-2 for j in range(v+1,n)):
                    rows(v+1)
                adj[v] ^= mask
                for j in neighbors:
                    adj[j] ^= 1<<v
                    residual[j] += 1

        rows(0)
    return dict(order=n,degree_two_vertices=int(single_defect),labeled=total,
                no_C4=four_free,no_C4_or_C8=avoid_both)


def main():
    results = [census(n,d) for n in range(1,10) for d in (False,True)]
    assert all(r['no_C4_or_C8'] == 0 for r in results)
    print(' n  degree-two  labeled  no C4  neither C4 nor C8')
    for r in results:
        if r['labeled']:
            print('{order:2} {degree_two_vertices:11} {labeled:8} {no_C4:6} {no_C4_or_C8:18}'.format(**r))
    print('The single degree-two vertex, when present, has fixed label 0.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    assert __debug__
    main()
