"""Exact physical cycle counts across a four-edge separator."""

import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import product
import json
from pathlib import Path


MATCHINGS = (((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2)))
LEFT = ((0,1),(1,2),(2,3),(3,0))
RIGHT = ((0,1),(1,3),(3,2),(2,0))
DONE = 'finished'


@cache
def transitions(state, inner, end):
    if state == DONE:
        return [(DONE,0)]
    result=[]
    for mask in range(1<<len(inner)):
        # Each prefix edge represents one disjoint path, already paid for.
        # Keep parallel edges distinct when an actual tile edge has its endpoints.
        adj=[[] for _ in range(8)]
        real=[e for i,e in enumerate(inner) if mask>>i&1]
        for a,b in (*state,*real):
            adj[a].append(b)
            adj[b].append(a)
        if any(len(row)>2 for row in adj):
            continue
        right=[u for u in range(4) if len(adj[u])==1]
        if end and right:
            continue
        for u in right:
            adj[u].append(4+u)
            adj[4+u].append(u)
        seen=set()
        pairs=[]
        closed=0
        for u,row in enumerate(adj):
            if not row or u in seen:
                continue
            stack=[u]
            seen.add(u)
            labels=[]
            while stack:
                v=stack.pop()
                if v>=4:
                    labels.append(v-4)
                for w in adj[v]:
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
            if labels:
                assert len(labels)==2
                pairs.append(tuple(sorted(labels)))
            else:
                closed+=1
        if closed and (closed>1 or pairs):
            continue
        target=DONE if closed else tuple(sorted(pairs))
        result.append((target,len(real)+len(right)))
    return result


def transfer(word, marked=None):
    partial={((),0):1}
    columns=[LEFT,*(MATCHINGS[i] for i in word),RIGHT]
    for i,inner in enumerate(columns):
        new=defaultdict(int)
        for (state,length),count in partial.items():
            for target,extra in transitions(state,inner,i+1==len(columns)):
                if i==marked and (target==DONE or len(target)!=2):
                    continue
                new[target,length+extra]+=count
        partial=new
    return {length:count for (state,length),count in partial.items() if state==DONE}


def physical_columns(word):
    cols=[LEFT,*(MATCHINGS[i] for i in word),RIGHT]
    g=[set() for _ in range(4*len(cols))]
    def add(u,v):
        assert u!=v and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    for i,edges in enumerate(cols):
        for x,y in edges:
            add(4*i+x,4*i+y)
        if i:
            for j in range(4):
                add(4*(i-1)+j,4*i+j)
    assert all(len(row)==3 for row in g)
    return g


def literal(word, marked=None):
    g=physical_columns(word)
    counts=Counter()
    for root in range(len(g)):
        def visit(u,first,seen,cross):
            if root in g[u] and first<u:
                closing=min(u,root)//4==marked and abs(u-root)==4
                if marked is None or cross+closing==4:
                    counts[len(seen)]+=1
            for v in g[u]-seen:
                if v>root:
                    hit=min(u,v)//4==marked and abs(u-v)==4
                    visit(v,first,seen|{v},cross+hit)
        for v in g[root]:
            if v>root:
                visit(v,v,{root,v},int(root//4==marked and v-root==4))
    return dict(counts)


def compare_orders():
    # Keep all four edges at the middle boundary, a fixed physical constraint.
    for n in range(2,7):
        first={}
        for word in product(range(3),repeat=n):
            lengths=transfer(word,n//2)
            dyadics=tuple(sorted(k for k in lengths if k>=4 and not k&(k-1)))
            key=tuple(sorted(word))
            if key in first and first[key][1]!=dyadics:
                previous,prev_dyadics=first[key]
                assert literal(previous,n//2)==transfer(previous,n//2)
                assert literal(word,n//2)==lengths
                return dict(words=[previous,word],dyadics=[prev_dyadics,dyadics],
                            boundary_after_column=n//2)
            first.setdefault(key,(word,dyadics))
    return None


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',type=Path)
    args=p.parse_args()
    total=0
    for n in range(4):
        for word in product(range(3),repeat=n):
            for marked in (None,n//2):
                assert transfer(word,marked)==literal(word,marked)
                total+=1
    witness=compare_orders()
    data=dict(histograms_checked=total,order_test=witness,
              marked_example=transfer((0,1,2,1),2))
    if args.check:
        assert json.loads(json.dumps(data))==json.loads(args.check.read_text())
        print(json.dumps(data))
    else:
        print(json.dumps(data,indent=2))


if __name__=='__main__':
    main()
