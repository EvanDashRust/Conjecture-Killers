"""Finite local controls for weighted_second_quotient.md and low_forest_cost.md."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random

cnt=Counter()
rng=Random(64294)


def powerset(xs):
    xs=list(xs)
    for m in range(len(xs)+1):
        yield from combinations(xs,m)


def feasible(g,bonus=None):
    # Does the proposed abstract incidence system pass weighted P?
    # bonus names one weight-two incidence.
    for exceptional in g:
        U=set(g)
        while U:
            nextU={v for v in U if len(g[v]&U)+
                   (1 if bonus and bonus[0]==v and bonus[1] in U else 0)
                   >=3-(v==exceptional)}
            if nextU==U:
                return False
            U=nextU
    return True


for n in range(4,7):
    for E in powerset(combinations(range(n),2)):
        g={i:set() for i in range(n)}
        for u,v in E:
            g[u].add(v)
            g[v].add(u)
        if min(map(len,g.values()))!=2 or sum(len(q)==2 for q in g.values())!=2:
            continue
        if any(len(g[u])>=4 and len(g[v])>=4 for u,v in E) or not feasible(g):
            continue
        cnt['simple_graphs']+=1
        tri={frozenset((i,j,k)) for i,j,k in combinations(g,3)
             if j in g[i] and k in g[i] and k in g[j]}
        while tri:
            group={tri.pop()}
            while True:
                new={t for t in tri if any(len(t&q)==2 for q in group)}
                if not new:
                    break
                group.update(new)
                tri-=new
            if len(group)<3:
                continue
            common=set.intersection(*(set(x) for x in group))
            assert len(common)==1
            center=common.pop()
            assert len(g[center])>=4
            rim=set.union(*(set(x) for x in group))-{center}
            assert len(rim)==len(group)+1
            assert sorted(len(g[x]&rim) for x in rim)==[1,1]+[2]*(len(rim)-2)
            cnt['large_fans']+=1
            for x in rim:
                if len(g[x])==3:
                    # The only hypothetical expanded rim surviving the
                    # individual deletion would have weight two toward c.
                    assert not feasible(g,(x,center))
                    cnt['weighted_rim_tests']+=1


# F stars, repeated low-leaf pairs, direct contacts and arbitrary simultaneous
# clipping. At a noncentral F site exactly two non-F incidences are available.
for n in range(2,6):
    for k in range(4):
        for lobes in combinations_with_replacement(combinations(range(n),2),k):
            load=Counter(v for t in lobes for v in t)
            if any(load[i]>2 for i in range(1,n)):
                continue
            for center_singles in range(4):
                if load[0]+n-1+center_singles<3:
                    continue
                names=[0]*center_singles+[i for i in range(1,n)
                                               for _ in range(2-load[i])]+list(range(n,n+k))
                if len(names)<3:
                    continue
                cnt['groups']+=1
                for S in powerset(range(len(names))):
                    if not S:
                        continue
                    A=Counter(x for i in S for x in
                              (lobes[names[i]-n] if names[i]>=n else [names[i]]))
                    assert all(A[v]<=2 for v in range(1,n))
                    degree=A[0]
                    for v in range(1,n):
                        if A[v]:
                            degree+=1+(A[v]==2)
                            assert A[v]+1+(A[v]==1)>=3
                    assert degree>=len(S)
                    cnt['hub_clips']+=1
                for x,y in combinations(range(k),2):
                    if not any(i!=j and i*j!=0 for i in lobes[x] for j in lobes[y]):
                        assert 0 in lobes[x] and lobes[x]==lobes[y]
                    cnt['lobe_pairs']+=1
                for a,b in combinations(range(len(names)),2):
                    root=names[a]
                    if root!=names[b]:
                        continue
                    assert root<n
                    for i,tag in enumerate(names):
                        if i==a or i==b:
                            continue
                        reach=lobes[tag-n] if tag>=n else (tag,)
                        tree=set()
                        for v in reach:
                            if v!=root:
                                if not root or not v:
                                    tree.add((root,v))
                                else:
                                    tree.update(((root,0),(0,v)))
                        deg=Counter(reach)
                        for x,y in tree:
                            deg[x]+=1
                            deg[y]+=2
                        assert deg[root]>=1 and all(v==root or deg[v]>=3 for v in deg)
                        cnt['coincident_clips']+=1


for n in range(2,9):
    # Vertex zero is the root, a leaf in the original tree.
    for parents in product(*(range(i) for i in range(1,n))):
        if parents.count(0)!=1:
            continue
        ch={i:set() for i in range(n)}
        for i,p in enumerate(parents,1):
            ch[p].add(i)
        spine={x for x in ch if ch[x]}
        ends={x for x in spine if not (ch[x]&spine)}
        marked={0}|ends|{x for x in spine if len(ch[x]&spine)>1}
        assert len(marked)<=3*len(ends)
        choices={x for x in spine-marked if ch[x]-spine}
        for bad in powerset(choices):
            f=len(ends)+len(bad)
            left=spine-marked-set(bad)
            assert all(x!=0 and len(ch[x]&spine)==1 for x in left)
            assert len(spine-left)<=4*f
            assert sum(parents[x-1] not in left for x in left)<=9*f
            cnt['backbones']+=1

D=64
for _ in range(20000):
    coords=sorted(rng.sample(range(124),rng.randint(2,16)))
    ps=[rng.choice([1,2,4,8]) for _ in coords]
    pairs=[]
    for i,j in combinations(range(len(ps)),2):
        A=coords[i]+ps[i],coords[i]-ps[i]+D
        B=coords[j]+ps[j],coords[j]-ps[j]+D
        z=len(set(A)&set(B))
        if z:
            assert z==1
            assert ps[i]+ps[j]+coords[j]-coords[i] in (D,2*max(ps[i],ps[j]))
            pairs.append((i,j))
    if max(Counter(x for pair in pairs for x in pair).values(),default=0)<=1:
        img={y for i,p in zip(coords,ps) for y in (i+p,i-p+D)}
        assert 2*len(img)>=3*len(ps)
        cnt['matching_layouts']+=1
        cnt['long_collisions']+=sum(coords[j]-coords[i]>8 for i,j in pairs)

# Independently count every end correction and intervening switch in the
# price formula, using arbitrary permitted integer costs in each position.
for _ in range(1000):
    n=rng.randint(3,14)
    inside=[rng.randint(0,12) for _ in range(n)]
    slots=[rng.randint(1,21) for _ in range(n-1)]
    F=[0]
    for a,b in zip(inside,slots):
        F.append(F[-1]+a+b)
    left=[rng.randint(0,12) for _ in range(n)]
    right=[rng.randint(0,12) for _ in range(n)]
    p=[1<<rng.randrange(6) for _ in range(n)]
    for i,j in combinations(range(0,n,2),2):
        values={p[i]+right[i]+sum(slots[i:j])+sum(inside[i+1:j])+
                len(s)+left[j]+p[j] for s in powerset(range(i+1,j,2))}
        base=F[j]-F[i]+p[i]+right[i]-inside[i]+p[j]+left[j]
        assert values==set(range(base,base+(j-i)//2+1))
        cnt['correction_tests']+=1

# Length-two rows with even arm prices and direct simultaneous tests.
for n in range(1,9):
    for p in product((2,4,8),repeat=n):
        hits=set()
        for i,j in combinations(range(n),2):
            total=p[i]+p[j]+2*(j-i)
            if not total&(total-1):
                hits.add((i,j))
        images=[(2*i+p[i],2*i-p[i]+64) for i in range(n)]
        for i,j in combinations(range(n),2):
            if set(images[i])&set(images[j]):
                assert (i,j) in hits
        if not hits:
            assert 2*n==len({z for pair in images for z in pair})<=n+32
        cnt['even_rows']+=1

# Check the interval step on synthetic rows. The earlier raw-pair search
# is independent of this chain of interval choices.
for _ in range(200):
    L=2
    D=64
    m=(D//2)*(12*L+1)
    p=[rng.choice((2,4,8)) for _ in range(3*m)]
    b=[rng.randint(2,8*L-1) for i in p]
    active=[int(i%32==31 or rng.randrange(3)==0) for i in range(len(p))]
    S=q=0
    for j in range(1,len(p)):
        S+=b[j-1]
        q+=active[j-1]
        A=p[0]+p[j]+S
        assert q>=2*(j+1)/D-1
        if j+1>=m:
            assert q>=12*L
            if j+1>m:
                assert max(A,oldA)<=min(A+q,oldA+oldq)
            oldA,oldq=A,q
            cnt['row_intervals']+=1

for key,n in sorted(cnt.items()):
    print(key,n)
