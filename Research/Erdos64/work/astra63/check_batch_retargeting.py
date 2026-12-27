"""Small independent checks of J_k, serial equality and batch-cycle opening.

No numerical minimum-order computation. Graphs in the topology tests may
have extra bivalents and dyadics. The opening test uses successful folds.
"""
from itertools import combinations, product
from collections import Counter
from math import comb


def edge(g,a,b):
    assert a!=b and a not in g[b]
    g[a].add(b);g[b].add(a)


def node(g):
    x=len(g)
    assert x not in g
    g[x]=set()
    return x


def path(g,x,y,d):
    r=[x]+[node(g) for _ in range(d-1)]+[y]
    for a,b in zip(r,r[1:]):edge(g,a,b)
    return r


def erase(g,S):
    return {u:g[u]-S for u in g if u not in S}


def copy(g):
    return {u:set(g[u]) for u in g}


def robust(g):
    # Compute compatibility under every deletion of <=2 other sites.
    adj={x:set(g)-{x} for x in g}
    for r in range(3):
        for D in combinations(g,r):
            alive=set(g)-set(D)
            while alive:
                todo=[alive.pop()]
                found=set(todo)
                while todo:
                    for y in g[todo.pop()]&alive:
                        alive.remove(y);found.add(y);todo.append(y)
                for a in found:adj[a]-=alive
                for a in alive:adj[a]-=found
    h=Counter()
    def extend(candidates,size):
        if size>=4:h[size]+=1
        while candidates:
            x=candidates.pop()
            extend(candidates & adj[x],size+1)
    extend(set(g),0)
    return h


def prism_prior(old,new,n):
    return tuple(old[i] for i in range(n,3,-1)) > tuple(new[i] for i in range(n,3,-1))


def skeleton(k,r,long=False,serial=False):
    # Trivalent nodes in K_{3,k} replaced by triangles.
    g={i:set() for i in range(k+3)}
    records=[]
    width=3 if long else 1
    mark=None
    for i in range(k):
        v=i+3
        if i>=r:
            for a in range(3):
                if i==r and a==0:
                    P=path(g,v,a,3)
                    mark=P[1:-1]
                else:path(g,v,a,width)
            continue
        p,b=node(g),node(g)
        sides=set()
        for x in (p,b):
            sides.update(path(g,v,x,5 if long else 1)[1:])
        edge(g,p,b)
        ends=[]
        for j,x in enumerate((p,b)):
            before=set(g)
            if not serial:
                row=path(g,x,j,(4+2*j) if long else 1)
                rho=row[-2]
            else:
                a,d,u,z=[node(g) for _ in range(4)]
                for h,l in combinations((a,d,u,z),2):
                    if {h,l}!={a,d}:edge(g,h,l)
                edge(g,a,x);edge(g,d,j)
                rho=d
            sides.update(set(g)-before)
            ends.append(rho)
        edge(g,v,2)
        records.append((v,tuple(ends),sides))
    return g,k+3+2*r,records,mark


def transfer(g,records,choices):
    new=copy(g)
    for (v,ends,_),x in zip(records,choices):
        if x is None:continue
        assert x!=v
        for label,rho in enumerate(ends):
            new[rho].remove(label);new[label].remove(rho)
        for rho in ends:edge(new,x,rho)
    return new


def cycles(g):
    # Report each undirected simple cycle once by its least site/orientation.
    for x in g:
        todo=[(x,)]
        while todo:
            p=todo.pop()
            for y in g[p[-1]]:
                if y==x and len(p)>=3 and p[1]<p[-1]:yield p
                if y>x and y not in p:todo.append(p+(y,))


def paths(g,x,y):
    todo=[(x,)]
    while todo:
        p=todo.pop()
        if p[-1]==y:
            yield len(p)-1
        else:
            for z in g[p[-1]]-set(p):todo.append(p+(z,))


def verify_batch():
    counts=Counter()
    for k,r,serial in product((4,5),(1,2),(False,True)):
        g,n,records,mark=skeleton(k,r,serial=serial)
        old=robust(g)
        expected=Counter({i:comb(n,i) for i in range(4,n+1)})
        if serial:expected[4]+=2*r
        assert old==expected
        for selection in product(*[[None,0,1,2,3+r,*mark] for _ in records]):
            active=sum(x is not None for x in selection)
            exposed=len(set(selection)&set(mark))
            if not active or exposed>=2*active:continue
            new=transfer(g,records,selection)
            if any(len(new[x])<3 for x in (0,1)):continue
            h=robust(new)
            assert prism_prior(old,h,len(g))
            assert h[n]<old[n]
            if exposed==0:assert h[4]<old[4]
            counts['systems']+=1
            counts['several_sides']+=active>=2
            counts['new_junctions']+=exposed>0
            counts['serial_cases']+=serial
            counts['marker_pair_deletions']+=comb(len(g),2)-comb(len(g)-len(mark),2)
    print('robust-vector controls',dict(counts))


def verify_openings():
    g,n,rows,mark=skeleton(5,2,long=True)
    V=set().union(*(s for v,ends,s in rows))
    exterior=erase(g,V)
    options=[]
    internal=set()
    for i,(v,ends,S) in enumerate(rows):
        core=erase(g,set(g)-S-{v})
        r=max(g)+1
        core[r]=set()
        for rho in ends:edge(core,r,rho)
        lengths={len(p) for p in cycles(core)}
        assert all(L&(L-1) for L in lengths)
        internal.update(lengths)
        prices=set(paths(core,v,r))
        assert prices=={9,10,11,12}
        options.append(prices)
    tests=tot=multi=0
    choices=[[0,1,2,5,*mark,7-v] for v,_,_ in rows]
    # For entries 3 and 4, 7-v is the other entry. This includes digons.
    for selection in product(*choices):
        full=transfer(g,rows,selection)
        actual={len(p) for p in cycles(full)}
        baseline=copy(exterior)
        dummies={}
        for (v,ends,S),x,menu in zip(rows,selection,options):
            dummy=max(baseline)+1
            baseline[dummy]=set()
            edge(baseline,v,dummy);edge(baseline,x,dummy)
            dummies[dummy]=menu
        expected=set(internal)
        for p in cycles(baseline):
            used=[dummies[y] for y in p if y in dummies]
            if len(used)>1:multi+=1
            for actual_prices in product(*used):
                expected.add(len(p)-2*len(used)+sum(actual_prices))
            tot+=1
        assert actual==expected,(selection,actual^expected)
        tests+=1
    print('physical opening controls',tests,'logical circuits',tot,
          'using both added links',multi)


def verify_serial():
    count=0
    for k in (2,3,4):
        for joins in product((0,1),repeat=k):
            g={}
            pairs=[]
            for i in range(k):
                a,b,c,d=[node(g) for _ in range(4)]
                for x,y in combinations([a,b,c,d],2):
                    if {x,y}!={a,b}:edge(g,x,y)
                pairs.append((a,b))
            for i,j in enumerate(joins):
                a,b=pairs[i][1],pairs[(i+1)%k][0]
                if j:edge(g,a,b)
                else:
                    for y in list(g[b]):
                        g[y].remove(b);edge(g,a,y)
                    del g[b]
            assert robust(g)==Counter({4:k})
            count+=1
    print('serial ring controls',count)


if __name__=='__main__':
    verify_batch()
    verify_openings()
    verify_serial()
