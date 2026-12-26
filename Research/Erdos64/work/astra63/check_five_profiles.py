"""Local finite checks for five_profiles.md. Standard Python, assertions on."""
from itertools import combinations,combinations_with_replacement,permutations,product
from collections import Counter
from sys import version_info

def graph(n,mask):
    g=[set() for _ in range(n)]
    for i,(x,y) in enumerate(combinations(range(n),2)):
        if mask>>i&1:
            g[x].add(y)
            g[y].add(x)
    return g

def ports(g):
    return [v for v,s in enumerate(g) if len(s)==2]

def paths(g,x,y):
    """All orders of simple x-y paths, including the constant path."""
    def walk(v,used):
        if v==y:
            yield len(used)
        else:
            for w in g[v]-used:
                yield from walk(w,used|{w})
    return walk(x,{x})

def rowsets(cols):
    rows=[set() for _ in range(1+max(map(max,cols)))]
    for i,col in enumerate(cols):
        for x in col:
            rows[x].add(i)
    return rows

def leaves(cols):
    return {i for i,r in enumerate(rowsets(cols)) if len(r)==1}

# Column triples of once-subdivided shapes. At each port include one leaf row.
# The designated leaf and its incident column both have number zero.
TRI=((0,1,2),(1,3,4),(2,3,5))
A0=((0,1,2),(1,3,4),(3,5,10),(4,5,6),(6,7,8),(2,7,9),(8,9,11))
A2=((0,1,2),(3,4,10),(1,3,5),(2,5,6),(6,7,8),(4,7,9),(8,9,11))
B=((0,1,2),(1,3,4),(3,5,6),(4,5,7),(7,8,10),(2,8,9),(6,9,11))
TEMPLATES=(TRI,A0,A2,B)
NAMES=('triangle','A0','A2','B')

def template_graph(cols):
    g=[set() for _ in cols]
    assert all(len(row)==len(set(row))==3 for row in cols)
    assert leaves(cols)=={0,len(rowsets(cols))-2,len(rowsets(cols))-1}
    assert 0 in cols[0]
    for e in rowsets(cols):
        if len(e)==2:
            x,y=e
            assert x not in g[y]
            g[x].add(y)
            g[y].add(x)
    assert len(ports(g))==3 and min(map(len,g))>=2
    return g

def verify_roots():
    for n,mask,types in [(3,7,[0]),(7,439472,[1,2]),(7,380208,[3])]:
        g=graph(n,mask)
        covers=[]
        for j in types:
            t=template_graph(TEMPLATES[j])
            reach=set()
            for p in permutations(range(n)):
                if all(g[p[x]]=={p[y] for y in nbs} for x,nbs in enumerate(t)):
                    reach.add(p[0])
            assert reach
            covers.append(len(reach))
            if len(types)>1:
                assert (j==2)==bool(t[min(t[0])]&t[0])
        assert sum(covers)==3
        print('mask',mask,'rooted classes',*covers)

def exterior():
    masks=(4098,13,74,22,40,208,164,352,1664,17664,2816,13312,10241,22528,8704)
    g=[{j for j in range(15) if z>>j&1} for z in masks]
    assert all(v not in g[v] and all(v in g[w] for w in g[v]) for v in range(15))
    assert len(ports(g))==3 and set(map(len,g))=={2,3}
    edges=[(x,y) for x,y in combinations(range(15),2) if y in g[x]]
    assert len(edges)==21
    # A pair of edge rows with an external return of length 2d has a
    # dyadic closure if a path of order k off the two edges has k+d dyadic,
    # allowing the half-length 2.
    covered=Counter()
    for e,f in combinations(edges,2):
        for x,y in (e,f):
            g[x].remove(y);g[y].remove(x)
        ks={k for x in e for y in f for k in paths(g,x,y)}
        for x,y in (e,f):
            g[x].add(y);g[y].add(x)
        for d in (1,2,3,4):
            covered[d]+=any(k+d in (2,4,8,16) for k in ks)
    assert list(covered.values())==[210]*4
    exterior_leaves=0
    for u in ports(g):
        for i,j in edges:
            g[i].remove(j);g[j].remove(i)
            assert any(k+1 in (2,4,8,16) for x in (i,j) for k in paths(g,u,x))
            g[i].add(j);g[j].add(i)
            exterior_leaves+=1
    assert exterior_leaves==63
    print('15-site shape, edge row to port leaf at exterior price 2',exterior_leaves)
    print('15-site shape, old-path tests for external prices 2,4,6,8',*covered.values())

def code_ok(h):
    """Independence, no word of weight one or two by column elimination."""
    rank={}
    n=1+max(map(max,h))
    for c in h:
        w=sum(1<<i for i in c)
        while w and w.bit_length() in rank:
            w^=rank[w.bit_length()]
        if not w:return False
        rank[w.bit_length()]=w
    seen={0}
    for i in range(n):
        w=1<<i
        for k in sorted(rank,reverse=True):
            if w>>(k-1)&1:
                w^=rank[k]
        if w in seen:return False
        seen.add(w)
    return True

def cycles_ok(h):
    # A cycle has as many distinct columns as distinct rows. There are
    # at most thirteen columns. Search from its least column.
    n=len(h)
    assert n<=13
    rows=rowsets(h)
    assert all(1<=len(r)<=3 for r in rows)
    nbr=[[] for _ in h]
    for i,row in enumerate(rows):
        for x,y in permutations(row,2):nbr[x].append((y,i))
    def cycle(start,x,d,cols,used):
        for y,row in nbr[x]:
            if used>>row&1:continue
            if y==start and d+1 in (2,4,8):return True
            if d+1<8 and y>start and not (cols>>y&1):
                if cycle(start,y,d+1,cols|1<<y,used|1<<row):return True
        return False
    return not any(cycle(x,x,0,1<<x,0) for x in range(n))

def overlays(h,t,cnt):
    """All partial identifications of a copy of t with a fixed h.

    A common column brings all three incident rows with it. Column zero
    and row zero must coincide. No other two leaf rows may coincide.
    """
    n,m=len(h),len(t)
    H,K=map(rowsets,(h,t))
    U,V=map(len,(H,K))
    boundary=leaves(h)
    lvs=leaves(t)-{0}
    def graph_rows(cols):
        return [{y:min(set(e)&set(f)) for y,f in enumerate(cols) if x!=y and set(e)&set(f)}
                for x,e in enumerate(cols)]
    ADH,ADT=map(graph_rows,(h,t))
    a={0:0}
    u={0}
    def matching(i=1):
        if i==m:
            yield from meet()
            return
        yield from matching(i+1)
        for y in range(1,n):
            if y not in u and all((z in ADT[i])==(w in ADH[y]) for z,w in a.items()):
                a[i]=y;u.add(y)
                yield from matching(i+1)
                del a[i];u.remove(y)
    def meet():
        # Pair rows between common columns are forced.
        r={0:0}
        for x,y in combinations(a,2):
            if y in ADT[x]:
                r[ADT[x][y]]=ADH[a[x]][a[y]]
        used=set(r.values())
        assert len(r)==len(used)
        slots=[]
        for x in a:
            lhs=tuple(sorted(set(t[x])-r.keys()))
            rhs=tuple(sorted(set(h[a[x]])-used))
            assert len(lhs)==len(rhs)
            choices=[]
            for perm in permutations(rhs):
                if all(not (v in lvs and w in boundary) for v,w in zip(lhs,perm)):
                    choices.append(dict(zip(lhs,perm)))
            if not choices:return
            slots.append(choices)
        same={i for y in u for i in h[y]}
        absent=tuple(sorted(set(range(V))-{i for z in a for i in t[z]}))
        free=set(range(U))-same
        def more(j,count=0):
            if j==len(absent):
                yield from insert()
                return
            v=absent[j]
            r[v]=U+count
            yield from more(j+1,count+1)
            for w in tuple(free):
                if len(H[w])+len(K[v])>3 or (v in lvs and w in boundary):continue
                r[v]=w;free.remove(w)
                yield from more(j+1,count)
                free.add(w)
            del r[v]
        def insert():
            ht=h+tuple(tuple(sorted(r[v] for v in t[x])) for x in range(m) if x not in a)
            cnt[0]+=1
            if code_ok(ht):
                cnt[1]+=1
                if cycles_ok(ht):
                    cnt[2]+=1
                    yield tuple(sorted(a.items())),tuple(r[i] for i in range(V))
        for choices in product(*slots):
            for rr in choices:r.update(rr)
            yield from more(0)
    yield from matching()

def check_pairs():
    expected={(0,0):{2:4},(0,1):{2:4},(0,2):{3:2},(0,3):{1:4},
              (2,2):{4:1,6:1},(2,3):{1:2}}
    print('pair, overlays, code passes, cycle passes, common columns x count')
    for i,j in combinations_with_replacement(range(4),2):
        count=[0]*3
        accepted=list(overlays(TEMPLATES[i],TEMPLATES[j],count))
        overlap=Counter(len(a) for a,r in accepted)
        print(NAMES[i],NAMES[j],*count,
              ' '.join('%dx%d'%(d,overlap[d]) for d in sorted(overlap)) or '-',flush=True)
        assert expected.get((i,j),{})==overlap
        if i==j==2:
            for a,r in sorted(accepted,key=lambda z:len(z[0])):
                print('  A2 mapping',a,'extra leaves',r[10:12])
                if len(a)==4:
                    assert a==((0,0),(1,1),(2,2),(3,3)) and 4 in r[10:12]
                else:
                    assert a==((0,0),(1,4),(2,3),(3,2),(4,1),(5,5)) and 8 in r[10:12]

if __name__=='__main__':
    assert __debug__
    print('Python','.'.join(map(str,version_info[:3])))
    verify_roots()
    exterior()
    check_pairs()
    print('PASS. Local results only.')
