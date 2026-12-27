"""Local records on a short longest path in four_shore_margin.md.

No order bound on the graph, graph package or catalogue of graphs is used.
Standard Python 3.10 or later, with assertions enabled.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def graph(n, edges):
    g = [set() for _ in range(n)]
    for u,v in edges:
        assert u!=v and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    return g


def lengths(g, a, b):
    def walk(x, seen):
        if x == b:
            yield len(seen)-1
        else:
            for y in g[x]-seen:
                yield from walk(y, seen|{y})
    return set(walk(a,{a}))


def tree_shapes(n):
    yield tuple((i-1,i) for i in range(1,n))
    if n >= 4:
        yield ((0,1),(0,2),(0,3))+(((3,4),) if n==5 else ())


def direct_trees(n):
    # Independent local check using every set of n-1 edges on up to five sites.
    for edges in combinations(combinations(range(n),2),n-1):
        g = graph(n, edges)
        todo = [0]
        for x in todo:
            todo.extend(g[x]-set(todo))
        if len(todo)==n and max(map(len,g))<=3:
            yield edges


def attachments(g, r):
    # Incidences are numbered in the order of their feet along the path.
    n=len(g)
    need = [max(0,2-len(g[v])) for v in range(n)]
    room = [3-len(g[v]) for v in range(n)]
    for a in product(range(n),repeat=r):
        if all(need[v]<=a.count(v)<=room[v] for v in range(n)):
            yield a


@cache
def patterns(r, direct=False):
    # (charged spare count, pairwise ear prices) -> one witness component.
    out={}
    if r==2:
        out[0,((1,),)] = (0,(),())
    for n in range(max(1,r-2),r+1):
        for E in (direct_trees(n) if direct else tree_shapes(n)):
            g=graph(n,E)
            price=[[2+min(lengths(g,u,v)) for v in range(n)] for u in range(n)]
            for a in attachments(g,r):
                opt=tuple((price[u][v],) for u,v in combinations(a,2))
                out[n+2-r,opt] = (n,E,a)
    if r==3:
        E=((0,1),(1,2),(2,3),(3,4),(4,0))
        g=graph(5,E)
        for a in permutations(range(5),3):
            opt=tuple(tuple(sorted(2+d for d in lengths(g,u,v))) for u,v in combinations(a,2))
            out[2,opt] = (5,E,a)
    return out


def records(b):
    # At an uncharged interior path site the extra edge must be supplied.
    # At either terminal it must also be supplied since the terminal is bivalent.
    for i in range(1,b):
        yield 1<<i,1,(),(0,())
    for r in range(2,6):
        for tips in combinations(range(b+1),r):
            if r>2 and min(y-x for x,y in zip(tips,tips[1:]))<3:
                continue
            for (k,options),(n,E,a) in patterns(r).items():
                ears=tuple((i,j,d) for (i,j),choices in zip(combinations(tips,2),options,strict=True) for d in choices)
                if any(d>j-i or d+j-i<5 or d+j-i in (8,16) for i,j,d in ears):
                    continue
                # Negative vertex numbers are local off-path vertices.
                if n:
                    local=tuple((-1-x,-1-y) for x,y in E)+tuple((i,-1-v) for i,v in zip(tips,a))
                else:
                    local=(tips,)
                yield sum(1<<i for i in tips),k,ears,(n,local)


def linked(p,q):
    # A union of two matchings, counting a shared pair twice, is one circuit.
    f=dict(p);f.update((b,a) for a,b in p)
    g=dict(q);g.update((b,a) for a,b in q)
    start=v=p[0][0]
    for i in range(len(p)):
        v=f[g[v]]
        if v==start:return i==len(p)-1
    raise AssertionError('matching structure')


def obstruction(chosen):
    pairs=tuple((x,y) for x,y,_ in chosen)
    price=sum(d for _,_,d in chosen)
    y=sorted(z for e in pairs for z in e)
    adjacent=tuple(zip(y[::2],y[1::2]))
    gaps=sum(b-a for a,b in adjacent)
    if price+gaps in (3,4,8,16) and linked(pairs,adjacent):
        return 'cycle'
    through=tuple(zip(y[1::2],y[2::2]+[y[0]]))
    if price>gaps and linked(pairs,through):
        return 'longer'
    return None


@cache
def compatible(A,B):
    for left,right in product(A,B):
        i,j,l=left
        u,v,h=right
        a,b,c,d=sorted((i,j,u,v))
        gaps=b-a+d-c
        separated=(i,j)==(a,b) or (u,v)==(a,b)
        crossed=(i,j) in ((a,c),(b,d))
        ok=(separated or l+h+gaps not in (3,4,8,16)) and (not crossed or l+h<=gaps)
        assert ok == (obstruction((left,right)) is None)
        if not ok:return False
    return True


def many(used):
    for k in range(3,len(used)+1):
        for selected in combinations(used,k):
            for chosen in product(*selected):
                reason=obstruction(chosen)
                if reason:return reason
    return 'survivor'


def literal(b,prototypes,reason):
    edges=[(i,i+1) for i in range(b)]
    n=b+1
    for size,local in prototypes:
        def image(i):
            return i if i>=0 else n-i-1
        edges.extend((image(i),image(j)) for i,j in local)
        n+=size
    g=graph(n,edges)
    assert all(len(x) in (2,3) for x in g) and sum(len(x)==2 for x in g)==4
    assert len(g[0])==len(g[b])==2
    if reason=='longer':
        assert max(lengths(g,0,b))>b
        return
    def forbidden(start,x,used):
        if len(used) in (3,4,8,16) and start in g[x]:return True
        if len(used)==16:return False
        return any(forbidden(start,y,used|{y}) for y in g[x]-used if y>start)
    assert reason=='cycle' and any(forbidden(v,v,{v}) for v in range(n))


def test(b):
    opts=list(records(b))
    starts=[[] for _ in range(b+1)]
    for rec in opts:
        starts[(rec[0]&-rec[0]).bit_length()-1].append(rec)
    c=Counter()
    def extend(left,spare,used,parts):
        c['calls']+=1
        if not left:
            if spare==0:
                reason=many(used)
                c[reason]+=1
                literal(b,parts,reason)
            return
        i=(left&-left).bit_length()-1
        for mask,k,ears,model in starts[i]:
            if mask&left!=mask or k>spare:continue
            if ears and any(not compatible(e,ears) for e in used):continue
            extend(left^mask,spare-k,used+(ears,) if ears else used,parts+(model,))
    extend((1<<(b+1))-1,2,(),())
    assert not c['survivor']
    print(b,len(opts),c['calls'],c['cycle'],c['longer'],c['survivor'])
    return c['cycle']+c['longer']


if __name__=='__main__':
    assert __debug__
    for r in range(2,6):
        assert patterns(r).keys()==patterns(r,True).keys()
        print('feet',r,'local price tables',len(patterns(r)))
    print('longest records calls cycle longer survivors')
    total=sum(test(b) for b in range(2,13))
    print('expanded checks after two-record filters',total)
    print('PASS. Finite portion of the four-port margin.')
