"""Combinatorial controls only for pooled_slot_growth.md.

No edge prices are used in the two frontier marking rounds. Synthetic exact
expressions need not satisfy the one-defect comparison.
"""
from itertools import combinations
from random import Random
from math import ceil,log2


def frontier(edges):
    taken=set()
    for i,(x,y) in enumerate(edges):
        if x not in taken and y not in taken:
            taken.update((x,y))
    assert all(x in taken or y in taken for x,y in edges)
    chosen={}
    for i,(x,y) in enumerate(edges):
        if x not in taken:
            chosen.setdefault(x,i)
        if y not in taken:
            chosen.setdefault(y,i)
    for p,i in chosen.items():
        assert p in edges[i]
        assert len(set(edges[i])&taken)==1
    assert len(chosen)==len(set(chosen.values()))
    all_poles=taken|set(chosen)
    assert all(x in all_poles and y in all_poles for x,y in edges)


def synthetic(seed):
    rng=Random(seed)
    tree={}
    next_vertex=2
    def addnode(shape,x,y,d,children,inside):
        root=len(tree)
        tree[root]=(shape,x,y,d,children,inside)
        return root
    def series(children):
        if len(children)==1:
            return children[0]
        j=len(children)//2
        a=series(children[:j]); b=series(children[j:])
        A=tree[a]; B=tree[b]
        assert A[2]==B[1]
        return addnode("S",A[1],B[2],A[3]+B[3],[a,b],A[5]|B[5]|{A[2]})
    def segment(x,y,d,depth):
        nonlocal next_vertex
        if d==1:
            return addnode("e",x,y,1,[],set())
        if depth and d>=3 and rng.randrange(2)==0:
            children=[strand(x,y,d,depth-1) for _ in range(2+rng.randrange(2))]
            return addnode("P",x,y,d,children,set().union(*(tree[v][5] for v in children)))
        return strand(x,y,d,depth)
    def strand(x,y,d,depth):
        nonlocal next_vertex
        children=[]
        while d:
            length=rng.randrange(1,min(d,10)+1)
            if length==d and not children:
                length=1
            d-=length
            z=y
            if d:
                z=next_vertex
                next_vertex+=1
            children.append(segment(x,z,length,depth))
            x=z
        return series(children)
    R=rng.randrange(6,100)
    root=segment(0,1,R,4)
    H=rng.randrange(3,10)
    initial={0,1}|{v for v in range(2,next_vertex) if rng.randrange(25)==0}
    minimal=[]
    for v,(typ,x,y,d,ch,inside) in tree.items():
        if d>H and all(tree[w][3]<=H for w in ch):
            assert typ=='S' and d<=2*H
            if not inside&initial:
                minimal.append(v)
    for u,v in combinations(minimal,2):
        a=tree[u];b=tree[v]
        assert not a[5]&b[5] and not a[5]&{b[1],b[2]} and not b[5]&{a[1],a[2]}
    marks=initial.copy()
    for v in minimal:
        xy=set(tree[v][1:3])
        if not xy&marks:
            marks.update(xy)
    assert all(set(tree[v][1:3])&marks for v in minimal)
    for v in minimal:
        marks.update(tree[v][1:3])
    for v,(typ,x,y,d,ch,inside) in tree.items():
        if d>H and not inside&marks:
            assert {x,y}<=marks and d<=2*H
    totals={}
    def visit(v,level):
        typ,x,y,d,ch,inside=tree[v]
        m=len(inside&marks)
        if m==0:
            assert d<=2*H
            return d,1
        totals[level]=totals.get(level,0)+m
        if typ=="P":
            w=min(ch,key=lambda u:len(tree[u][5]&marks))
            assert 2*len(tree[w][5]&marks)<=m
            return visit(w,level+1)
        assert typ=="S"
        l,a=visit(ch[0],level);r,b=visit(ch[1],level)
        return l+r,a+b
    length,leaves=visit(root,0)
    assert length==R and length<=2*H*leaves
    for level,val in totals.items():
        # A parallel node can be followed by a balanced series whose
        # constituent is a parallel part before it begins another series.
        assert val*(1<<level) <= len(marks)*(1+ceil(log2(R)))
    return len(tree),len(minimal),leaves


if __name__=="__main__":
    assert __debug__
    pairs=list(combinations(range(6),2))
    for mask in range(1<<len(pairs)):
        frontier([p for i,p in enumerate(pairs) if mask>>i&1])
    print("frontiers on six possible poles",1<<len(pairs))
    trials=[synthetic(seed) for seed in range(1000)]
    print("balanced expression samples",len(trials))
    print("nodes, unmarked minimal large expansions, retained leaves",
          tuple(map(sum,zip(*trials))))
