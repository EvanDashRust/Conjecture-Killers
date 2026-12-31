"""Finite controls for point_core_cut, point_label_projection and point_density.

The paths, residue classes and group charges below are checked directly.
The tests do not prove any of the external expansion or density statements.
"""
from itertools import combinations,product
from math import gcd
from random import Random
rng=Random(92641)

def widths(p,q,ell,z,w):
    assert z!=w and z and w
    return 2*(3*q-ell)+abs(z)+abs(z-w)+abs(w)

def gains(p,q,ell,x):
    assert p>ell and q>ell and len(x)==3 and x[0]<x[1]<0<x[2]
    one=[2*(2*q+abs(z)-ell) for z in x]
    both={(i,j):widths(p,q,ell,x[i],x[j]) for i,j in combinations(range(3),2)}
    assert both[0,1]-one[0]==2*q
    assert one[1]+one[2]-both[1,2]==2*(q-ell)
    values=[0]+one+list(both.values())
    assert 2*ell%gcd(*values)==0
    return values

def physical(p,q,ell,offsets,guards):
    # One main tripod in each of three disjoint copies. There are
    # two ordinary rails in each copy. A point label names one actual
    # site throughout, even when different copies are used.
    g={}
    def edge(s,t):
        assert s!=t and t not in g.get(s,())
        g.setdefault(s,set()).add(t)
        g.setdefault(t,set()).add(s)
    def leg(s,t,price,key):
        path=[s]+[(key,j) for j in range(price-1)]+[t]
        assert len(path)==price+1
        for u,v in zip(path,path[1:]):edge(u,v)
        return path
    def binpt(a,b,c):return ("bin",a,b,c)
    def segment(c,b,u,v):
        s=1 if v>=u else -1
        return [binpt(c,b,t) for t in range(u,v+s,s)]
    def concat(parts):
        out=list(parts[0])
        for line in parts[1:]:
            assert out[-1]==line[0]
            out.extend(line[1:])
        return out
    qarm={}
    cross={};direct={}
    for copy in range(3):
        for name,a,b in (("I",0,2),("J",offsets[0],offsets[-1])):
            sites=segment(copy,name,a,b)
            for s,t in zip(sites,sites[1:]):edge(s,t)
        for i,pos in enumerate(offsets):
            qarm[copy,i]=leg(binpt(copy,"J",pos),("y",i),q,(copy,"aux",i))
        x=binpt(copy,"I",0); c=("c",copy)
        xc=leg(x,c,p-ell,(copy,"p"))
        jc=leg(binpt(copy,"J",0),c,q-ell,(copy,"q"))
        cy=leg(c,("y",3),ell,(copy,"ell"))
        qarm[copy,3]=concat([jc,cy])
        cross[copy]=concat([xc,jc[::-1]])
        direct[copy]=concat([xc,cy])
    outer=leg(("y",4),binpt(0,"I",2),p,("last",))
    parts=[outer,segment(0,"I",2,0)]
    coords=offsets+[0]
    if guards:
        parts.append(cross[0])
        last=3
        for j,h in enumerate(list(guards)+[3]):
            if j:parts.append(qarm[j,last][::-1])
            parts.append(segment(j,"J",coords[last],coords[h]))
            parts.append(qarm[j,h])
            last=h
    else:
        parts.append(direct[0])
    path=concat(parts)
    assert len(set(path))==len(path)
    assert all(v in g[u] for u,v in zip(path,path[1:]))
    assert path[0]==("y",4) and path[-1]==("y",3)
    assert [t[1] for t in path if t[0]=="y"]==[4]+list(guards)+[3]
    return len(path)-1-(2*p+2)

def local_checks():
    count=0
    for ell in (1,2):
        for p,q in product(range(ell+1,ell+5),repeat=2):
            for z,w,h in product(range(1,4),repeat=3):
                x=[-z-w,-z,h]
                opts=[()]+[(i,) for i in range(3)]+list(combinations(range(3),2))
                rows=[physical(p,q,ell,x,a) for a in opts]
                assert rows==gains(p,q,ell,x)
                count+=len(rows)
    print("explicit paths in one, two or three repeated occurrences",count)

def correction():
    count=0
    for p in range(2,130):
        table={0:0};E=200
        for i in range(2*p):
            ell=rng.randint(1,min(2,p-1))
            q=rng.randint(ell+1,E)
            z,w=sorted(rng.sample(range(1,90),2))
            opts=gains(p,q,ell,[-w,-z,rng.randint(1,90)])
            table={(v+s)%(2*p):v+s for v in table.values() for s in opts}
        a=gcd(4,2*p)
        for j in range(0,2*p,a):
            assert table[j]<=20*E*p
            count+=1
    print("covered residues from varying even subgroups",count)

def groups():
    seen=0
    for _ in range(300):
        n=rng.randint(15,130)
        records=[]
        order=list(range(n));rng.shuffle(order)
        W=[set(rng.sample(order,rng.randint(1,n//4))) for j in range(18)]
        near={x:set() for x in order};excluded=set(order[:5])
        for a in order[:n//2]:
            for b in order[n//2:]:
                if rng.randrange(9)==0:
                    near[a].add(b);near[b].add(a)
        for x in tuple(excluded & set(order[:n//2])):
            excluded.update(near[x])
        def boundary(Q):
            return set().union(*(near[t] for t in Q))-Q
        old=set()
        parts=[]
        for row in W:
            new=row-old-excluded;old.update(new)
            parts.append(new)
        pos={x:i for i,part in enumerate(parts) for x in part}
        fee=0
        for i,part in enumerate(parts):
            for j in part:
                for y in near[j]-excluded:
                    if y in pos and pos[y]<=i:continue
                    assert y in boundary(W[i])-excluded
                    fee+=1
        assert fee<=sum(len(boundary(w)-excluded)*len(p) for w,p in zip(W,parts))
        seen+=fee
    print("cross-group and exterior edge charges",seen)

def negative():
    # Direct private links to one repeated name along one path.
    # This violates simplicity of the projected incidence graph.
    costs={4*(j-i)+2 for i,j in combinations(range(80),2)}
    assert all(x&(x-1) for x in costs)
    print("repeated-name obstruction on one bin retained")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    local_checks();correction();groups();negative()
