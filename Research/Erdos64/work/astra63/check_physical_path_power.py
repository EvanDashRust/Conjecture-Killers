"""Local finite checks for physical_path_power.md, with Python 3 assertions."""
from itertools import combinations, product
from random import Random
rng=Random(591236)

def adjacent_graph(n,edges):
    g=[set() for v in range(n)]
    for a,b in edges:
        assert a!=b
        g[a].add(b); g[b].add(a)
    return g

def connected(g,avoid):
    start=next(i for i in range(len(g)) if i!=avoid)
    seen={start,avoid}; stack=[start]
    while stack:
        for x in g[stack.pop()]-seen:
            seen.add(x);stack.append(x)
    return len(seen)==len(g)

def find_bypasses(g,m):
    pset=set(range(m+1))
    routes=[]
    for i in range(m):
        stack=[[i]]
        while stack:
            p=stack.pop()
            for x in g[p[-1]]-set(p):
                if x not in pset:
                    stack.append(p+[x])
                elif x>i and (len(p)>1 or x>i+1):
                    routes.append(p+[x])
    return routes

def vine(g,m):
    routes=find_bypasses(g,m)
    used=[]; r=1
    while True:
        opt=max((p for p in routes if p[0]<r),key=lambda p:p[-1])
        assert opt[-1]>r
        used.append(opt);r=opt[-1]
        if r==m: break
    if len(used)==1:
        c=used[0]+list(range(m-1,-1,-1))
        assert c[0]==c[-1] and len(set(c))==len(c)-1
        return len(used)
    rails=[]
    for parity in (0,1):
        t=[0]
        for e in used[parity::2]:
            assert e[0]>=t[-1]
            t+=list(range(t[-1]+1,e[0]+1))+e[1:]
        t+=list(range(t[-1]+1,m+1))
        assert len(t)==len(set(t)) and all(b in g[a] for a,b in zip(t,t[1:]))
        rails.append(t)
    assert set(rails[0])&set(rails[1])=={0,m}
    pris=sum((1 for t in rails for a,b in zip(t,t[1:]) if b==a+1 and b<=m))
    gaps=[]
    for a,b in zip(used,used[1:]):
        rung=list(range(b[0],a[-1]+1))
        assert len(rung)>=2
        assert not (set(rung[1:-1]) & set(rails[0]+rails[1]))
        gaps.append(rung)
    assert pris+sum(len(r)-1 for r in gaps)==m
    for parity in (0,1):
        for rail in rails:
            prev=0
            for r in gaps[parity::2]:
                tips=set(rail)&set(r)
                assert len(tips)==1
                tip=tips.pop(); assert tip in (r[0],r[-1])
                assert rail.index(tip)>prev
                prev=rail.index(tip)
    return len(used)

def all_vines():
    tests=0
    for n in range(3,7):
        for m in range(2,n):
            path={(i,i+1) for i in range(m)}
            other=sorted(set(combinations(range(n),2))-path)
            for bits in product((0,1),repeat=len(other)):
                g=adjacent_graph(n, list(path)+[e for e,b in zip(other,bits) if b])
                if min(map(len,g))<2 or not all(connected(g,i) for i in range(n)):
                    continue
                vine(g,m);tests+=1
    print("all labelled 2-connected graphs with a designated path through order 6",tests)

# A,B have coordinates r doubled, so the mid-gap site has odd coordinate.
def tip(side,r):
    return (side,2*r)
def rung(r):
    return [tip(0,r)]+[(2+j,r) for j in range(2+r%5)]+[tip(1,r)]
def rail(side,left,right):
    assert left<=right
    return [(side,z) for z in range(left,right+1)]
def glue(*parts):
    route=[]
    for part in parts:
        if not route: route=list(part)
        else:
            assert route[-1]==part[0]
            route.extend(part[1:])
    return route
def joins(parts):
    # Verify that these paths constitute one simple physical cycle.
    used=set();g={}
    for part in parts:
        assert len(part)>=2 and len(set(part))==len(part)
        for a,b in zip(part,part[1:]):
            e=frozenset((a,b)); assert e not in used
            used.add(e)
            g.setdefault(a,set()).add(b);g.setdefault(b,set()).add(a)
    assert all(len(vs)==2 for vs in g.values())
    start=next(iter(g)); stack=[start];seen={start}
    while stack:
        for x in g[stack.pop()]-seen:
            seen.add(x);stack.append(x)
    assert len(g)==len(seen)==len(used)
    return len(used)

def jump(a,b,role1,role2):
    # -1 means interior of integer rung, 0,1 rail tip, 2,3 rail midpoint.
    assert role1==-1 or role2==-1
    left=role1%2 if role1!=-1 else 1-role2%2
    right=1-left
    if role2!=-1:assert right==role2%2
    u,v=2*a+int(role1>=2),2*b-int(role2>=2)
    def stem(role,side,r,x):
        if role!=-1:return [(side,x)]
        rr=rung(r)[::1 if side==0 else -1]
        return rr[:rng.randrange(2,len(rr))]
    s=glue(rail(left,2*a,u),stem(role1,left,a,u))
    t=glue(rail(right,v,2*b)[::-1],stem(role2,right,b,v))
    bridge=s+[(9,a)]+t[::-1]
    switches=list(range(a+1,b))
    if len(switches)%2==0:switches.pop()
    assert len(switches)>=b-a-2
    side=right; cur=2*a
    path=[(side,cur)]
    for r in switches:
        path=glue(path,rail(side,cur,2*r),rung(r)[::1 if side==0 else -1])
        side=1-side;cur=2*r
    assert side==left
    path=glue(path,rail(side,cur,2*b))
    assert not(set(bridge)&set(path))
    return [bridge,path]

def ladders():
    count=0
    cases=[(i,j) for i,j in product(range(-1,4),repeat=2) if -1 in (i,j)]
    for n in range(1,9):
        for w in range(9,25):
            for case in cases:
                r=1; parts=[rung(1)];lower=0
                for k in range(n):
                    a=r+rng.randrange(1,10);b=a+w
                    parts.extend(rail(s,2*r,2*a) for s in range(2))
                    links=jump(a,b,*(case if k==0 else rng.choice(cases)))
                    parts.extend(links)
                    lower+=(w-2)*3
                    r=b
                parts.extend(rail(s,2*r,2*r+2) for s in range(2))
                parts.append(rung(r+1))
                assert joins(parts)>=lower
                count+=1
    print("multiple disjoint interval exchanges and diagonal end types",count)

def closing():
    tests=0
    for i in range(20,30):
        for j in range(i+17,i+40):
            for ell,rgt in product(range(9),repeat=2):
                # The cap can touch the rail in any way inside its window.
                # Here the access lengths on opposite sides can differ.
                x=2*(i+8);y=2*(j-8)
                cap1=rail(0,x-ell,x)[::-1]+[(20,i)]+rail(1,x-rgt,x)
                cap2=rail(0,y,y+rgt)+[(20,j)]+rail(1,y,y+ell)[::-1]
                bound=joins([cap1,cap2,rail(0,x,y),rail(1,x,y)])
                assert bound==len(cap1)+len(cap2)-2+2*(y-x)
                tests+=1
    print("facing windows with independent rail visits",tests)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    all_vines();ladders();closing()
