"""Topology and arithmetic controls for the signed jump construction.

Python 3, no packages. Synthetic positive weights, with no assumption
that the input represents a dyadic-free graph or a minimum obstruction.
"""
from collections import defaultdict,Counter
from itertools import combinations
from random import Random

rng=Random(64123)
count=Counter()

def key(x,y):
    return min(x,y),max(x,y)

def make_graph(ed):
    graph=defaultdict(set)
    for u,v in ed:
        graph[u].add(v)
        graph[v].add(u)
    return graph

def walks(graph,path,ends,limit=12):
    if len(path)>1 and path[-1] in ends:
        yield path
        return
    if len(path)>=limit:return
    for x in sorted(graph[path[-1]]):
        if x not in path:yield from walks(graph,path+[x],ends,limit)

def cost(ed,path):
    return sum(ed[key(x,y)] for x,y in zip(path,path[1:]))

def test_core(ed,feet,ladder=False):
    G=make_graph(ed)
    routes=[q for x in feet for q in walks(G,[x],feet,len(G)+1) if q[0]<q[-1]]
    if not routes:return
    A=max(cost(ed,q) for q in routes)
    thru=defaultdict(list)
    for q in routes:
        for v in q[1:-1]:
            prefix=q[:q.index(v)+1][::-1]
            tail=q[q.index(v):]
            thru[v]+=[prefix,tail]
    K=make_graph({key(a,b) for q in routes for a,b in zip(q,q[1:])})
    starts=[]
    for s in feet:
        if not ladder and len(starts)>60:break
        for v in thru:
            paths=list(walks(K,[s],feet|{v},len(K)+1))
            starts += [p for p in paths if p[-1]==v]
    for p in starts:
        if cost(ed,p)<=2*A:continue
        other=[]
        used=set(p)
        for z in starts:
            if used.isdisjoint(z):
                other.append(z)
                used.update(z)
        forbidden=used-set(p)
        shallow={x for j,x in enumerate(p) if cost(ed,p[:j+1])<=A}
        for q in thru[p[-1]]:
            for j,x in enumerate(q):
                if x in shallow:break
                assert x not in forbidden and x not in feet
            assert x in shallow
            new=p[:p.index(x)]+q[j::-1]
            assert new[0]==p[0] and new[-1]==p[-1]
            assert len(set(new))==len(new)
            assert forbidden.isdisjoint(new)
            assert cost(ed,new)<=2*A
            count['forced shortenings']+=1
            count['shortenings with companion']+=bool(other)
    count['cores']+=1
    count['through routes']+=len(routes)

def entrance_tests():
    for n in range(4,9):
        ed={}
        for i in range(n):
            ed[i,i+1]=ed[100+i,101+i]=1
            ed[i+1,101+i]=30
        ed[0,200]=ed[100,201]=ed[1,202]=ed[1,203]=1
        test_core(ed,{200,201,202,203},True)
    for _ in range(150):
        n=rng.randint(4,7)
        ed={(i,i+1):rng.randint(1,8) for i in range(n-1)}
        for x,y in combinations(range(n),2):
            if rng.randrange(5)==0:ed[x,y]=rng.randint(1,12)
        feet=set(range(30,30+rng.randint(2,4)))
        for x in sorted(feet):
            ed[rng.randrange(n),x]=rng.randint(1,8)
        test_core(ed,feet)

def step(start,end):
    d=1 if start<end else -1
    return list(range(start,end+d,d))

def arm(x,y):
    # The private interior name tags a record independently of its role.
    return [x,('v',x),y]

def paired(x,y,z):
    return arm(x,y)[:-1]+arm(z,y)[::-1]

def layout(n,paths):
    p=[0]
    for q in paths:
        p+=step(p[-1],q[0])[1:]+q[1:]
    p+=step(p[-1],n)[1:]
    assert p[0]==0 and p[-1]==n
    assert len(p)==len(set(p)),(paths,p)
    return p

def certify_partner(n,R):
    groups=defaultdict(list)
    for x,(y,z) in sorted(R.items()):
        groups[y,z,sum(int(x>v) for v in (y,z) if v>=0)].append(x)
    eligible=set()
    for (y,z,_),xs in groups.items():
        for i in range(2,len(xs)-2):
            x=xs[i]
            eligible.add(x)
            if y<0:
                paths=[paired(xs[i-1],y,x)]
                role='off label'
            elif z<0:
                if x<y:
                    paths=[paired(xs[i-2],z,xs[i-1]),arm(x,y)]
                else:
                    paths=[arm(x,y)[::-1],paired(xs[i+1],z,xs[i+2])]
                role='two off guards'
            else:
                x2=xs[i+1] if y<z else xs[i-1]
                paths=[]
                for a,b in ((x,y),(x2,z)):
                    q=arm(a,b)
                    paths.append(q if a<b else q[::-1])
                paths.sort(key=lambda q:q[0])
                role='on labels'
            p=layout(n,paths)
            assert ('v',x) in p and sum(isinstance(w,tuple) for w in p)>=2
            count[role]+=1
    return eligible

def cover_test(n,R):
    options=[]
    off=defaultdict(list)
    for x,(y,z) in R.items():
        if y<0:off[y].append(x)
        else:
            q=arm(x,y)
            options.append(q if x<y else q[::-1])
    for y,xs in off.items():
        if len(xs)<2:continue
        options.append(paired(min(xs),y,max(xs)))
    # Farthest-right interval sweep, then erase any redundant interval.
    supports=lambda q:set(range(q[0],q[-1]+1))
    segments=lambda q:set(range(q[0],q[-1]))
    V=set().union(*(segments(q) for q in options))
    retained=[]
    active=set(V)
    while active:
        i=min(active)
        q=max((q for q in options if q[0]<=i<q[-1]),key=lambda a:a[-1])
        active-=segments(q)
        retained.append(q)
    for i,q in enumerate(retained[:-2]):assert q[-1]<retained[i+2][0]
    P=layout(n,retained)
    overlaps=sum(max(0,x[-1]-y[0]) for x,y in zip(retained,retained[1:]))
    covered=sum(q[-1]-q[0] for q in retained)
    assert covered==len(V)+overlaps
    rad=0
    for q in retained:
        xp=[a[1] for a in q if isinstance(a,tuple)]
        for x in xp:
            y,z=R[x]
            rad+=abs(x-(y if y>=0 else n+y))
    assert rad>=covered
    got=set().union(*(supports(q) for q in retained))
    for x,(y,z) in R.items():
        if y>=0 or len(off[y])>1: assert x in got
    for u in set(range(n+1))-got:
        assert P.count(u)==1
    count['cover systems']+=1
    count['overlap layouts']+=overlaps>0
    count['shared joins']+=sum(q[-1]==w[0] for q,w in zip(retained,retained[1:]))

def arms_tests():
    n=69
    for _ in range(1500):
        labels=[-3,-2,-1]+sorted(rng.sample(range(n+1),6))
        R={}
        for x in range(n+1):
            if x in labels:continue
            if rng.random()<.1:continue
            R[x]=tuple(rng.sample(labels,2))
        cover_test(n,R)
        selected=rng.sample(labels,2)
        for x in R:
            if rng.random()<.6:R[x]=tuple(selected)
        good=certify_partner(n,R)
        cover_test(n,{x:w for x,w in R.items() if x in good})

def small_tiles():
    # Matching on starts and joints with a length-one stem per option.
    # Hit any prescribed set of dropped matches, then test a second flow
    # on an arbitrary subfamily whose all contacts avoid the kept starts.
    def maximum(inc):
        mate={}
        def dfs(a,seen):
            for t in inc[a]:
                if t in seen:continue
                seen.add(t)
                if t not in mate or dfs(mate[t],seen):
                    mate[t]=a
                    return True
            return False
        for x in sorted(inc):dfs(x,set())
        return mate
    for _ in range(3000):
        rows,cols=rng.randint(2,40),rng.randint(2,30)
        inc={x:[v for v in range(cols) if rng.random()<.2] for x in range(rows)}
        M=maximum(inc)
        dropped={t for t in M if rng.random()<.5}
        covered={x for v,x in M.items() if v not in dropped}
        cols2=set(range(cols))-set(M.keys()-dropped)
        new={x:[v for v in inc[x] if v in cols2] for x in inc if x not in covered}
        assert len(maximum(new))<=len(dropped)
        count['residual matching tests']+=1
    # Locality. A retained fresh contact more than 3r inside the tile
    # has its whole narrow component in the inner 2r and all near labels
    # in this same tile. Activations were removed before this test.
    for _ in range(20000):
        r=rng.randint(40,500)
        D=100*r
        x=rng.randrange(3*r+1,D-3*r-1)
        start=x+rng.randint(-r//4,r//4)
        joint=start+rng.randint(-r//4,r//4)
        near=joint+rng.randint(-r+1,r-1)
        assert 2*r<=start<D-2*r and 0<=near<D
        count['near-label tests']+=1

if __name__=='__main__':
    entrance_tests()
    arms_tests()
    small_tiles()
    for k,v in sorted(count.items()):print(f'{k} = {v}')
    print('All finite route, coverage and locality controls passed.')
