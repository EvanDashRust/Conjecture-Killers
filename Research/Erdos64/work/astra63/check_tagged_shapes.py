"""Small physical control at the two-step links of tagged_tree_payment.md.

Try one or two crossing paths of length at most four together with their
attachment walks of total cost at most four. All selected marks are
literal vertices. Two walks on one side may share any initial segment.
This checks the price-two tests and looks for an example where requiring
the full through comparison would reject a true configuration.
"""
from itertools import combinations_with_replacement as cwr, product
from collections import Counter, defaultdict
from check_tagged_trees import ok_two,B,C,mask

def links():
    for p in (2,3,4):
        for i in range(5-p):
            for j in range(5-p-i):
                for w in range(1,1<<(p-1)):
                    yield p,i,j,w

def make(rows,lengths,common):
    n=3
    edges=[(0,2),(2,1)]
    marks=set()
    arcs=[]
    poles=[]
    for base in range(2):
        paths=[]
        for z,row in enumerate(rows):
            pre=common[base] if z else 0
            route=paths[0][:pre+1] if z else [base]
            for _ in range(row[base+1]-pre):
                edges.append((route[-1],n))
                route.append(n)
                n+=1
            paths.append(route)
        poles.append([route[-1]for route in paths])
    if lengths:marks.add(2)
    hs=[0,0]
    for q,(p,i,j,w) in enumerate(rows):
        walk=[poles[0][q],*range(n,n+p-1),poles[1][q]]
        n+=p-1
        edges.extend(zip(walk,walk[1:]))
        for r in range(1,p):
            if not (w>>(r-1)&1):continue
            marks.add(walk[r])
            hs[0]|=1<<(i+r)
            hs[1]|=1<<(j+p-r)
        if p==3 and w==3:
            for z,d in enumerate((i,j)):
                hs[z]|=(B,C)[d]
    G=defaultdict(set)
    for x,y in edges:G[x].add(y);G[y].add(x)
    # All simple paths in these tiny graphs are generated in both directions.
    cycles=set();dist=set()
    for s in G:
        stack=[(s,{s})]
        while stack:
            v,seen=stack.pop();d=len(seen)-1
            if v!=s and s in marks and v in marks:dist.add(d)
            if d>=2 and s in G[v]:cycles.add(d+1)
            stack.extend((u,seen|{u})for u in G[v]-seen)
    return hs,cycles,dist

def main():
    tally=Counter();counter=None
    for k in [1,2]:
        for rows in cwr(links(),k):
            r=range(1+min(a[1]for a in rows))if k==2 else [0]
            s=range(1+min(a[2]for a in rows))if k==2 else [0]
            for joint in product(r,s):
                for marked in [False,True]:
                    tally['examined']+=1
                    (h,g),cyc,ds=make(rows,marked,joint)
                    if cyc&{4,8,16} or ds&{2,6,14,30}:continue
                    tally['survived']+=1
                    assert ok_two(h,g)
                    if h&B or g&B:tally['with B']+=1
                    if h&C or g&C:tally['with C']+=1
                    if any(h>>x&1 and g>>(4-x)&1 for x in (1,2,3)):
                        tally['naive test fails']+=1
                        if counter is None:counter=(rows,joint,marked,h,g,sorted(cyc),sorted(ds))
    print(dict(sorted(tally.items())))
    print('example of a false full through comparison',counter)
    assert counter is not None
    print('physical shape checks passed')
if __name__=='__main__':
    main()
