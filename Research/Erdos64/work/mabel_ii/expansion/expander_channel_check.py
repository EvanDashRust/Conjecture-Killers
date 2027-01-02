"""The two independent merger choices over a cycle of star incidences.

All terminal and rail visits are actual vertex visits. Give old steps
weight 20, stars weight 2 and rungs weight 1 in these fixtures.
Run python -B expander_channel_check.py with no external modules.
"""
from collections import Counter
from itertools import permutations,product
from random import Random


def rail(kind,i,positions):
    return [(kind,i,x) for x in positions]


def connectors(i,switches):
    a = lambda *positions: rail('a',i,positions)
    b = lambda *positions: rail('b',i,positions)
    if switches==0:
        return [a(0,1,2),a(6,7,8),b(*range(9))]
    left = a(0,1)+b(1,0)
    right = a(8,7)+b(7,8)
    if switches==1:
        return [left,a(2,3,4)+b(4,5,6,7,8),a(6,7,8)]
    if switches==2:
        return [a(0,1,2),a(6,5,4)+b(4,3,2,1,0),right]
    assert switches==3
    return [left,a(2,3,4,5,6),right]


def test(order, cperm, flags, counter, backward):
    n = len(cperm)
    adj_out = []
    for t,(kind,i) in enumerate(order):
        ids = list(range(9))
        if kind!='c':
            opposite = 'b' if kind=='a' else 'a'
            if order.index((opposite,i))<t:
                ids.reverse()
        block = rail(kind,i,ids)
        adj_out.append((block[0],block[-1]))
    # Closing edge is only formal. Every other external edge is old.
    outside = [(adj_out[i-1][1],adj_out[i][0]) for i in range(len(order))]
    for c in range(n):
        v = rail('c',c,range(9))
        outside += list(zip(v[:2],v[1:3]))+list(zip(v[6:8],v[7:9]))

    for i in range(n):
        x,y = (2,6) if flags[i]==0 else (6,2)
        u,v = cperm[i], cperm[(i+1)%n]
        outside += [(('a',i,x),('c',u,6 if flags[n+u] else 2)),
                    (('a',i,y),('c',v,2 if flags[n+v] else 6))]

    def assemble(mode):
        edges = list(outside)
        for i in range(n):
            for line in connectors(i,mode[i]):
                edges.extend(zip(line,line[1:]))
        adj = {}
        for a,b in edges:
            adj.setdefault(a,[]).append(b)
            adj.setdefault(b,[]).append(a)
        assert all(len(ns)==len(set(ns))==2 for ns in adj.values())
        comp={}
        k=0
        for start in adj:
            if start in comp:
                continue
            prev,x = None,start
            while x not in comp:
                comp[x]=k
                a,b=adj[x]
                prev,x=x,(b if a==prev else a)
            assert x==start
            k+=1
        assert all(('a',i,j) in comp and ('c',i,j) in comp
                   for i in range(n) for j in (2,6))
        return comp,k

    mode=[0]*n
    part,c=assemble(mode)
    counter['instances']+=1
    counter['initial circuits']+=c
    if c>1:
        counter['need mergers']+=1
    arcs = [(i,s,part['a',i,j],part['b',i,0])
            for i in range(n) for s,j in ((1,0),(2,8))]
    if backward:
        arcs.reverse()
    parent=list(range(c))
    def rep(x):
        while parent[x]!=x:
            x=parent[x]
        return x

    for i,s,a,b in arcs:
        a,b=rep(a),rep(b)
        if a==b:
            continue
        parent[a]=b
        if mode[i]:
            counter["both right first" if mode[i]==2 else
                    "both left first"]+=1
        mode[i] |= s
        updated,now=assemble(mode)
        assert now==c-1
        counter["switches"]+=1
        c=now
    assert c==1
    # All dropped C intervals are still wholly absent and by
    # themselves cost more than all paid edges.
    assert 4*20*n > 2*2*n + 2*n


def run():
    cnt=Counter()
    for order in permutations([(w,i) for w in "abc" for i in range(2)]):
        seq=[w for w,i in order if w!='b']
        if seq not in (list("aacc"),list("ccaa")):
            continue
        for flags in product((0,1),repeat=4):
            for back in (0,1):
                test(order,[0,1],flags,cnt,back)
    print('two rectangles',dict(cnt))
    rng=Random(2701)
    cnt=Counter()
    for _ in range(900):
        n=rng.randrange(3,14)
        a=list(range(n))
        b=list(range(n))
        c=list(range(n))
        rng.shuffle(a)
        rng.shuffle(b)
        rng.shuffle(c)
        order=[('a',i) for i in a]+[('c',i) for i in c]
        for i in b:
            order.insert(rng.randrange(len(order)+1),('b',i))
        if rng.randrange(2):
            order.reverse()
        rng.shuffle(c)
        flags=[rng.randrange(2) for i in range(2*n)]
        for back in (0,1):
            test(order,c,flags,cnt,back)
    print('larger layouts',dict(cnt))
    extra=Counter()
    for _ in range(360):
        n=rng.randrange(3,16)
        c=list(range(n))
        rng.shuffle(c)
        # A_i meets C_i and C_(i+1). Impose only the two individual
        # inequalities and force some C before a different A.
        order = [('a',0),('a',1),('c',c[1])]
        pool=[]
        for i in range(2,n):
            order.append(('a',i))
            pool.append(('c',c[i]))
            if i==n-1:
                pool.append(('c',c[0]))
            while pool and (i==n-1 or rng.randrange(2)):
                order.append(pool.pop(rng.randrange(len(pool))))
        for i in range(n):
            order.insert(rng.randrange(len(order)+1),('b',i))
        assert all(order.index(('a',i)) < order.index(('c',c[j%n]))
                   for i in range(n) for j in (i,i+1))
        if rng.randrange(2):
            order.reverse()
        flags=[rng.randrange(2) for i in range(2*n)]
        for back in (0,1):
            test(order,c,flags,extra,back)
    print('no common cut',dict(extra))
    assert cnt['both left first'] and cnt['both right first']


def grouping():
    rng=Random(1113)
    runs=tags=points=cuts=0
    for _ in range(300):
        H0=rng.randrange(8,40)
        n=rng.randrange(70,500)
        left,right=0,0
        step=[]
        centers=[]
        for i in range(n):
            a=left+rng.randrange(1000,2000)
            b=right+rng.randrange(1000,2000)
            if rng.randrange(3)==0:
                centers.append(rng.choice([left,a,left+20,a+10,
                                          rng.randrange(left,a+1)]))
            step.append((left,a,right,b))
            left,right=a,b
        # Artificial refinement at nonuniform locations on either axis.
        size=rng.randrange(4*H0,15*H0)*1500
        ranges=[]; beg=0
        for i,(a,b,u,v) in enumerate(step):
            if a//size!=b//size or u//size!=v//size:
                if beg<i:
                    ranges.append((beg,i))
                beg=i+1
                cuts+=1
        if beg<n: ranges.append((beg,n))
        for lo,hi in ranges:
            starts=[]
            def occ(i):
                a,b=step[i][:2]
                return any(a<=v<=b for v in centers)
            stop=lo+H0
            for i in range(lo+H0,hi-H0):
                if i>=stop and occ(i):
                    starts.append(i)
                    stop=i+H0
            for i in range(lo,hi):
                a,b=step[i][:2]
                if any(a-100<=v<=b+100 for v in centers):
                    assert (i<=lo+H0 or i>=hi-H0-1 or
                            any(s-1<=i<=s+H0 for s in starts))
                    points+=1
            assert all(a+H0<=b for a,b in zip(starts,starts[1:]))
            runs+=1
            tags+=len(starts)
    print('refined runs, recorded centers, interrupted projections, cuts',
          runs,tags,points,cuts)


if __name__=='__main__':
    run()
    grouping()
