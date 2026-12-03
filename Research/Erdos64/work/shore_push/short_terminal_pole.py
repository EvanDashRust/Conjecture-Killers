"""Find an internally dyadic-free narrow pole with d>=4 and b<=8.

The candidate geometry follows from a longest path in a 3-connected
terminal-edge completion. The search keeps arbitrary degrees on the path.
"""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache


def valid(b, pieces):
    adj = [set() for _ in range(b+1)]
    def add(a,c):
        adj[a].add(c)
        adj[c].add(a)
    for a in range(b):
        add(a,a+1)
    for sz, links in pieces:
        base=len(adj)
        adj.extend(set() for _ in range(sz))
        for a,c in links:
            add(a if a>=0 else base-1-a,c if c>=0 else base-1-c)
    def terminals(v,seen,depth):
        if v == b:
            return 4<=depth<=b
        for u in adj[v]:
            if not (seen>>u)&1 and not terminals(u,seen|1<<u,depth+1):
                return False
        return True
    if not terminals(0,1,0):
        return False
    def cycles(v, root, seen, depth):
        for u in adj[v]:
            if u==root:
                if depth+1>=4 and (depth+1)&depth==0:
                    return False
            elif u>root and not (seen>>u)&1 and not cycles(u,root,seen|1<<u,depth+1):
                return False
        return True
    return all(cycles(u,u,1<<u,0) for u in range(len(adj)))


def templates(b):
    pieces = set()
    for i,j in combinations(range(b+1),2):
        p=(0,((i,j),))
        if j>i+1 and valid(b,[p]):
            pieces.add(p)
    # With three feet, the farthest leaves have distance at most two.
    # With four feet at least one consecutive gap would be two, which
    # makes a square. Use the independent, looser bound of three tree sites.
    for k in (3,4):
        for feet in combinations(range(b+1),k):
            if min(j-i for i,j in zip(feet,feet[1:]))<2:
                continue
            for sz in (1,2,3):
                for masks in product(range(1,1<<sz), repeat=k):
                    if masks>tuple(sum(1<<(sz-1-v) for v in range(sz) if mask>>v&1)
                                   for mask in masks):
                        continue
                    nbr=[{f for f,mask in zip(feet,masks) if mask>>v&1} for v in range(sz)]
                    if any(len(ns)+(v>0)+(v+1<sz)<3 for v,ns in enumerate(nbr)):
                        continue
                    if any(abs(a-c)+2 > feet[i+1]-feet[i]
                           for i in range(k-1) for a in range(sz) for c in range(sz)
                           if masks[i]>>a&1 and masks[i+1]>>c&1):
                        continue
                    internal=tuple((-v-1,-v-2) for v in range(sz-1))
                    attach=tuple((f,-v-1) for v in range(sz) for f in sorted(nbr[v]))
                    p=(sz,internal+attach)
                    if valid(b,[p]):
                        pieces.add(p)
    return sorted(pieces)


def search(b):
    pieces=templates(b)
    feet=[{v for edge in p[1] for v in edge if v>=0} for p in pieces]
    options=[[i for i,f in enumerate(feet) if v in f] for v in range(b+1)]
    # All path sites require exactly one more incidence to reach their
    # minimum. More are allowed, including at either terminal.
    full=(1<<(b+1))-1
    covered=[sum(1<<v for v in f) for f in feet]
    checked=0
    @lru_cache(None)
    def explore(mask, used):
        nonlocal checked
        checked+=1
        if not valid(b,[p for i,p in enumerate(pieces) if mask>>i&1]):
            return None
        if used==full:
            return tuple(i for i in range(len(pieces)) if mask>>i&1)
        v=min((v for v in range(b+1) if not used>>v&1),key=lambda v:len(options[v]))
        for i in options[v]:
            witness=explore(mask|1<<i,used|covered[i])
            if witness is not None:
                return witness
        return None
    result=explore(0,0)
    return dict(longest=b,templates=dict(Counter(sz for sz,_ in pieces)),
                calls=checked,witness=result)


if __name__ == '__main__':
    for b in range(4,9):
        print(search(b))
