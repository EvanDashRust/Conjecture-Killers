"""Reproduce graph6 enumerations. Requires geng 2.9.3 and abstract_screen."""

import argparse
from subprocess import PIPE, Popen, run


def bare_check(row, n):
    graph = row.split()[0]
    assert ord(graph[0])-63 == n
    adj = [set() for _ in range(n)]
    k = 0
    for j in range(n):
        for i in range(j):
            if (ord(graph[1+k//6])-63) >> (5-k % 6) & 1:
                adj[i].add(j)
                adj[j].add(i)
            k += 1
    assert sorted(map(len, adj)) == [2]*3+[3]*(n-3)
    for start in range(n):
        todo = [(start, frozenset([start]))]
        while todo:
            v, used = todo.pop()
            if len(used) >= 3 and start in adj[v]:
                assert len(used) & (len(used)-1)
            todo.extend((w, used | {w}) for w in adj[v]-used if w > start)


def test(generator, screen, n, group):
    if group == 'general':
        flags, lo, hi, allowed = '-qcfd2', (3*n-1)//2, 2*n-3, 2
    else:
        allowed = 3 if group == 'three' else 2
        flags, lo = '-qcfd2D3', (3*n-allowed)//2
        hi = lo
    generator_args = [generator, flags, str(n), f'{lo}:{hi}']
    screen_args = [screen, str(max(9, n)), 'minimal', 'full', str(allowed)]
    with Popen(generator_args, stdout=PIPE) as source:
        p = run(screen_args, stdin=source.stdout, stdout=PIPE, stderr=PIPE)
        if p.returncode or source.wait():
            raise RuntimeError((generator_args, screen_args, p.stderr))
    print(group, n, p.stderr.decode('ascii').strip(), flush=True)
    survivors = p.stdout.decode('ascii').splitlines()
    for row in survivors:
        print(row)
    expected = {3: 1, 7: 2, 15: 1}.get(n, 0) if group == 'three' else 0
    assert len(survivors) == expected, (group, n, survivors[:3])
    assert all(row.split()[1] == '0' for row in survivors)
    for row in survivors:
        bare_check(row, n)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--geng', default='geng')
    parser.add_argument('--screen', default='abstract_screen')
    parser.add_argument('--group', choices=['general', 'cubic', 'three'])
    parser.add_argument('--limit', type=int, default=20)
    args = parser.parse_args()
    groups = [('general', range(4, 17)), ('cubic', range(16, 21, 2)),
              ('three', range(3, 18, 2))]
    for group, sizes in groups:
        if args.group and group != args.group:
            continue
        for n in sizes:
            if n <= args.limit:
                test(args.geng, args.screen, n, group)
