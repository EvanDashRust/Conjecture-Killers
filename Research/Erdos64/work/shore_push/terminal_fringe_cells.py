"""Exact two-seam cycle DP for cubic shortest-terminal-cycle fringes of depth one."""
import itertools
from collections import Counter

from periodic_rung_blocks import dyadic, internal_dyadic, paths


def cell_data(word):
    modules = list(word)
    orders = [list(range(len(word))), list(reversed(range(len(word))))]
    vertices = []
    rails = [[], []]
    for side,label in enumerate(('U','L')):
        for j in orders[side]:
            for _ in range(1+(modules[j]==label)):
                rails[side].append(len(vertices))
                vertices.append(j)
    edges = [p for rail in rails for p in zip(rail,rail[1:])]
    for j,kind in enumerate(modules):
        feet = [v for v,unit in enumerate(vertices) if unit==j]
        if kind=='R':
            edges.append(tuple(feet))
        else:
            v=len(vertices)
            vertices.append(None)
            edges.extend((v,f) for f in feet)
    adj=[set() for _ in vertices]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    a,b = (r[0] for r in rails)
    c,d = (r[-1] for r in rails)
    left = {l for l,_ in paths(adj,a,b)}
    right = {l for l,_ in paths(adj,c,d)}
    transit = set()
    for u,v in ((c,d),(d,c)):
        if a in (b,v) or u in (b,v):
            continue
        for l,mask in paths(adj,a,u,(1<<b)|(1<<v)):
            transit.update(l+m for m,_ in paths(adj,b,v,mask))
    return internal_dyadic(adj),left,right,transit


def check_words():
    kinds = ['R','U','L','RU','UR','RL','LR']
    data = {kind:cell_data(kind) for kind in kinds}
    for kind,menu in data.items():
        print(kind,tuple(sorted(s) if isinstance(s,set) else s for s in menu))
    levels = Counter()
    stop_lengths = Counter()
    complete = []
    longest = ''
    def descend(word,open_turns):
        nonlocal longest
        levels[len(word)]+=1
        if len(word)>len(longest.split()):
            longest=' '.join(word)
        if word and not any(dyadic(t+2) for t in open_turns):
            complete.append(' '.join(word))
        for kind,(inside,left,right,transit) in data.items():
            cycles = {a+2+b for a in open_turns for b in left}
            forbidden = [x for x in cycles if dyadic(x)]
            if inside or forbidden:
                if forbidden:
                    stop_lengths[min(forbidden)]+=1
                continue
            new_turns = right | {a+2+b for a in open_turns for b in transit}
            descend(word+[kind],new_turns)
    # A terminal cap has a single left-to-right return of length zero,
    # with two new seam edges from the one terminal to the distinct sockets.
    descend([], {0})
    print('prefix counts',sorted(levels.items()))
    print('least obstructing dyadics',sorted(stop_lengths.items()))
    print('longest surviving prefix',longest)
    print('complete dyadic-free two-poles',complete)


if __name__=='__main__':
    check_words()
