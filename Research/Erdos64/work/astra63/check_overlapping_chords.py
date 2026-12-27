"""Local overlap and switch checks. Use with assertions enabled."""
from itertools import combinations, permutations, product

pieces = {
    "T":"01 12 20",
    "P":"01 12 23 34 40",
    "X":"01 12 23 34 40 25 56 60",
    "R2":"01 12 20 13 34 45 50",
    "R4":"01 12 20 13 34 45 50 46 63",
    "R5":"01 12 20 13 34 45 50 26 64",
    "R6":"01 12 20 13 34 45 50 56 67 73",
}
M={"r":{3,4,5,6},"a":{2,5,6},"s":{4,5},"w":{3,4,5},
   "h":{3,4,5,6,7},"v":{4,5,6,7}}
# Labelling from the short-cycle table. At R2, node 2 corresponds to socket 1.
def kind(x,y):
    p={x,y}
    if p=={1,4}:return "s"
    if p=={3,5}:return "w"
    return "r" if 1 in p else "a"


def local():
    kept=[]
    for key,data in pieces.items():
        edges=[tuple(map(int,e)) for e in data.split()]
        ns=[set() for _ in range(1+max(map(max,edges)))]
        for i,j in edges:ns[i].add(j);ns[j].add(i)
        cover=set()
        def walk(p):
            if len(p)==6:
                if p[0] in ns[p[-1]] and sum(len(ns[i]&set(p)) for i in p)>12:
                    cover.update(p)
                return
            for w in ns[p[-1]]-set(p):walk(p+[w])
        for x in range(len(ns)):walk([x])
        if len(cover)<len(ns):continue
        kept.append(key)
        def paths(x,y,seen):
            if x==y:
                yield len(seen)
                return
            for w in ns[x]-seen:
                yield from paths(w,y,seen|{w})
        ports=[v for v,a in enumerate(ns) if len(a)==2]
        for x,y in combinations(ports,2):
            prices=set(paths(x,y,{x}))
            if key=='R2':tag=kind(1 if x==2 else x,1 if y==2 else y)
            else:tag="v" if key=="R4" and 5 not in (x,y) else "h"
            assert prices==M[tag] and (4 in prices or 2 in prices),(key,x,y,prices)
        low=[]
        for mask in range(1,1<<len(ns)):
            size=mask.bit_count()
            e=sum(mask>>x&mask>>y&1 for x,y in edges)
            cut=sum((mask>>x^mask>>y)&1 for x,y in edges)
            if size<len(ns):assert cut>=2
            assert 3*size-2*e>=3
            if 3*size-2*e==3:low.append(size)
        print(key,"sizes at deficit three",sorted(low))
    assert kept==["R2","R4","R5"]


def hit(*names):
    a={0}
    for n in names:a={i+j for i in a for j in M[n]}
    return any(k>=4 and k&(k-1)==0 for k in a)


def turns():
    names=tuple(M)
    assert all(hit(x,y) == ({x,y}!={"a","s"}) for x,y in product(names, repeat=2))
    assert all(hit(x,y) for x in ('v','h') for y in names)
    sockets=(1,3,4,5)
    cases=0
    # P arrives at U at i, Q at j. P departs via k, Q via l.
    for i,j,k,l in permutations(sockets):
        if kind(i,j)!='s' or kind(i,k) not in "ra" or kind(j,l) not in "ra":continue
        assert kind(k,l)=='w'
        if kind(j,k)!='a':continue
        for m,n,p,q in permutations(sockets):
            # On the reversed double, P at V uses m, Q uses n.
            if kind(m,n)!='s' or kind(n,p) not in "ra" or kind(m,q) not in "ra":continue
            assert kind(m,p) in "ra" and kind(i,k) in "ra"
            cases+=1
    assert cases
    print("Reversed double switches",cases)
    assert all(hit('v','s',*('r',)*i) for i in range(3))
    assert hit('v','v','v')
    # For an arbitrarily long r-run, the attainable sums are full.
    # A miss in the w+s case needs minimum minus one to be a power.
    assert (min(M["w"])+min(M["s"])-1)%3==0
    assert all(pow(2,j,3)!=0 for j in (1,2))
    assert {sum(x) for x in product(M["a"],repeat=3)}>=set(range(12,19))
    for k in range(1,8):
        for x in names:
            if not hit(*('a',)*k,x):
                assert k==1 and x=="s"
    print("Local returns and last triangle checked")


def assignment():
    # Three physical L sockets at each of three L sites. Central holes
    # go to leaves 3,4,5 and the other three tracks form a triangle.
    leaves=[(i,3+i) for i in range(3)]
    rim=list(combinations(range(3),2))
    changes=0
    for a,b in leaves:
        for c,d in rim:
            if a in (c,d):continue
            for end in (c,d):
                assert end<3 and end!=a
                changes+=1
    print("Central track changes to a different L",changes)
    assert 74*43532473-24*(2**27)==177530
    print("Sample coefficient margin",74*43532473-24*(2**27))


if __name__=="__main__":
    local()
    turns()
    assignment()
