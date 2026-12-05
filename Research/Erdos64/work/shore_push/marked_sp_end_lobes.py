"""Exact SP grammar with a shared apex. Boundary paths are capped at length 8."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from functools import cache
from itertools import permutations, product


PATHS = ((0, 1), (0, 2), (1, 2), (0, 2, 1), (0, 1, 2), (1, 0, 2))
PATH_INDEX = {seq: i for i, seq in enumerate(PATHS)}
EIGHT = (1 << 9) - 1
FORBIDDEN = (1 << 4) | (1 << 8)
BASE = (1, 1, 2, 0, 0, 0, 0, 0)


@cache
def lengthsum(first, second):
    result = 0
    while first:
        bit = first & -first
        result |= second << (bit.bit_length() - 1)
        first ^= bit
    return result & EIGHT


def canonical(path):
    return path if path[0] < path[-1] else path[::-1]


@cache
def rules(operation, mark):
    if operation == 'p':
        maps = ((0, 1, 2), (0, 1, 2))
    elif operation == 's':
        maps = ((0, 3, 2), (3, 1, 2))
    else:
        # The first operand has a single genuine pole at 0, and a ghost at 3.
        maps = ((0, 3, 2), (0, 1, 2))
    vocabulary = []
    for mapping in maps:
        vocabulary.append([(index, tuple(mapping[k] for k in oriented))
                           for index, path in enumerate(PATHS)
                           for oriented in (path,path[::-1])])
    if mark:
        vocabulary.append([(0, (2, 3)), (0, (3, 2))])
    outputs = set()
    cycles = set()
    ids = tuple(range(len(vocabulary)))
    for count in range(1, len(ids)+1):
        for chosen in permutations(ids, count):
            for words in product(*(vocabulary[source] for source in chosen)):
                path = words[0][1]
                keys = [6*chosen[0]+words[0][0]]
                for source, (key, word) in zip(chosen[1:],words[1:]):
                    if path[-1] != word[0]:
                        break
                    path = (*path, *word[1:])
                    keys.append(6*source+key)
                else:
                    key = tuple(sorted(keys))
                    if path[0] == path[-1]:
                        if len(set(path[:-1])) == len(path)-1:
                            cycles.add(key)
                    elif (path[0] < 3 and path[-1] < 3 and len(set(path)) == len(path)):
                        out = canonical(tuple(k for k in path if k<3))
                        outputs.add((key, PATH_INDEX[out]))
    return tuple(sorted(cycles)), tuple(sorted(outputs))


def assemble(left, right, operation):
    if operation == 'p' and left[2] & right[2] & 2:
        return None
    mark = operation == 's' and left[1] + right[0] == 2
    cycles, outputs = rules(operation, mark)
    masks = (*left[2:], *right[2:], 2)
    table = {}

    def combine(keys):
        if keys not in table:
            if len(keys) == 1:
                return masks[keys[0]]
            table[keys] = lengthsum(masks[keys[0]], combine(keys[1:]))
        return table[keys]

    if any(combine(keys) & FORBIDDEN for keys in cycles):
        return None
    result = [0]*6
    for keys, index in outputs:
        result[index] |= combine(keys)
    if operation == 'p':
        degrees = min(3,left[0]+right[0]), min(3,left[1]+right[1])
    elif operation == 's':
        degrees = left[0], right[1]
    else:
        degrees = min(3,left[0]+right[0]), right[1]
    return (*degrees, *result)


def complete(signature):
    degree = signature[1]
    # Paths from t to the apex, avoiding s or using s once.
    lengths = signature[4] | signature[7]
    return degree == 3 or degree == 2 and not (lengths & ((1<<3)|(1<<7)))


def flip(sig):
    a,b,st,sx,tx,sxt,stx,tsx = sig
    return b,a,st,tx,sx,sxt,tsx,stx


def close(sig):
    if not complete(sig):
        return None
    a,b,st,sx,tx,sxt,stx,tsx = sig
    return a,sx | stx | (lengthsum(st,2) if b==2 else 0)


def graft(one, two, at_right):
    degree, sx = one
    ghost=(degree,0,0,sx,0,0,0,0)
    result=assemble(ghost,flip(two) if at_right else two,'g')
    return flip(result) if at_right and result is not None else result


def search(limit):
    states = {BASE: 'e'}
    by_size = defaultdict(list, {1: [BASE]})
    for size in range(2,limit+1):
        for left_size in range(1,size):
            for left in by_size[left_size]:
                for right in by_size[size-left_size]:
                    for operation in ('p','s'):
                        if operation=='p' and left>right:
                            continue
                        result = assemble(left,right,operation)
                        if result is None or result in states:
                            continue
                        expr = f'{operation}({states[left]},{states[right]})'
                        states[result] = expr
                        by_size[size].append(result)
                        if complete(result):
                            print('LOBE', size, result, expr, flush=True)
                            return states
        print('minimum edges',size,'new signatures',len(by_size[size]),flush=True)
        largest = max(i for i, ss in by_size.items() if ss)
        if size>=2*largest:
            print('SATURATED',len(states),'signatures')
            return states
    raise RuntimeError('clean closure not yet saturated')


def longest_dag(edges):
    active = set()
    depth = {}
    def visit(site):
        if site in active:
            raise ValueError('repeatable zero-cost context')
        if site not in depth:
            active.add(site)
            depth[site] = max((1+visit(child) for child in edges[site]), default=0)
            active.remove(site)
        return depth[site]
    return max(visit(site) for site in list(edges))


def contexts(states):
    edges = defaultdict(set)
    producers = defaultdict(list)
    for left,right in product(states,repeat=2):
        for op in ('s','p'):
            out=assemble(left,right,op)
            if out is not None:
                assert out in states
                edges[left].add(out)
                edges[right].add(out)
                producers[out].append((left,right))
    print('clean DAG depth',longest_dag(edges))
    @cache
    def max_size(state):
        return max((max_size(left)+max_size(right) for left,right in producers[state]),default=1)
    print('maximum physical edge count of a clean state',max(map(max_size,states)))
    # Omitting the hole's paths and apex contacts only weakens the restrictions.
    # Treat its two endpoint degrees as already saturated to avoid adding marks.
    hole=(3,3,0,0,0,0,0,0)
    queue=deque([hole]); seen={hole}; edges=defaultdict(set)
    while queue:
        prev=queue.popleft()
        for clean in states:
            for left,right,op in ((prev,clean,'s'),(clean,prev,'s'),(prev,clean,'p')):
                out=assemble(left,right,op)
                if out is None:
                    continue
                edges[prev].add(out)
                if out not in seen:
                    seen.add(out);queue.append(out)
    print('one-hole states',len(seen),'unary DAG depth',longest_dag(edges))
    # Add one-pole closing and grafting. This covers all cutvertex attachments.
    queue=deque([hole,(3,0)]); seen=set(queue); edges=defaultdict(set)
    while queue:
        prev=queue.popleft()
        if len(prev)==2:
            options=(graft(prev,clean,at_right) for clean in states for at_right in (False,True))
        else:
            options=[close(prev),close(flip(prev))]
            for clean in states:
                options.extend((assemble(prev,clean,'s'),assemble(clean,prev,'s'),assemble(prev,clean,'p')))
        for out in options:
            if out is not None:
                edges[prev].add(out)
                if out not in seen:
                    seen.add(out);queue.append(out)
    print('generalized one-hole states',len(seen),'unary DAG depth',longest_dag(edges))


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--limit', type=int, default=35)
    contexts(search(parser.parse_args().limit))
