"""Graph path and independent table controls, with assertions enabled.

The small graph generator uses symmetry cuts and is a source of test cases.
No claim about a census, or about graphs at the one-defect minimum.
"""
from itertools import combinations, combinations_with_replacement, product
from random import Random
from collections import Counter


def spectra_cases(n, target):
    g = [set() for _ in target]
    def bad(a,b):
        # Adding ab must avoid closing a 4 or 8 cycle.
        def step(x, s, length):
            if x==b:
                return length in (3,7)
            if length == 7:
                return False
            return any(step(y,s|{y},length+1) for y in g[x]-s)
        return step(a,{a},0)
    def extend(i):
        if i==n:
            if not all(len(g[v])==target[v] for v in range(n)):
                return
            for omit in range(n):
                used={int(omit==0)}
                todo=list(used)
                while todo:
                    j=todo.pop()
                    new=g[j]-used-{omit}
                    used.update(new)
                    todo.extend(new)
                if len(used)<n-1:
                    return
            ds={}
            for start in range(4):
                costs=[[] for _ in range(4)]
                def walk(x, seen):
                    if x<4:
                        costs[x].append(len(seen)-1)
                    for y in g[x]-seen:
                        walk(y,seen|{y})
                walk(start,{start})
                for j in range(4):
                    ds[start,j]=(min(costs[j]),max(costs[j]))
            yield ds
            return
        quota=target[i]-len(g[i])
        if quota<0:
            return
        buckets={}
        for j in range(i+1,n):
            if len(g[j])<target[j]:
                buckets.setdefault((target[j],tuple(sorted(g[j]))),[]).append(j)
        def choices(ll,num):
            if num==0:
                yield []
            elif ll:
                for c in range(min(len(ll[0]),num)+1):
                    for rest in choices(ll[1:],num-c):
                        yield ll[0][:c]+rest
        for js in choices(list(buckets.values()),quota):
            added=[]
            for j in js:
                if bad(i,j):
                    break
                added.append(j)
                g[i].add(j)
                g[j].add(i)
            else:
                if all(target[r]-len(g[r])<=n-1-i for r in range(i+1,n)):
                    yield from extend(i+1)
            for j in added:
                g[i].remove(j)
                g[j].remove(i)
    yield from extend(0)


def graph_checks(last=10):
    tally=Counter()
    for n in range(4,last+1):
        for target in combinations_with_replacement((2,3,4,5),n):
            if sum(target)%2 or target.count(2)>4 or target[-1]>=n:
                continue
            if sum(d*(d-1) for d in target)>n*(n-1):
                continue
            for spec in spectra_cases(n,target):
                tally['graphs']+=1
                tally['high']+=int(max(target)>3)
                for pair in combinations(range(4),2):
                    other=sorted(set(range(4))-set(pair))
                    d=[spec[x,y][0] for x in pair for y in other]
                    b=[spec[x,y][1] for x in pair for y in other]
                    gs=[b[k]-2*d[k] for k in range(4)]
                    if d[0]+d[3]==d[1]+d[2]:
                        assert max(gs)>=1
                        tally['additive']+=1
                    if target[3]==2 and min(gs)==-2:
                        assert max(min(gs[0],gs[3]),min(gs[1],gs[2]))>=1
                        tally['bad']+=1
                    for p in range(-2*n,2*n+1):
                        left=sum(max(2*p+b[j],b[j+2]) for j in (0,1))
                        right=sum(min(p+d[j],d[j+2]) for j in (0,1))
                        assert left>=2+2*right,(n,target,spec,pair,p)
                        tally['charges']+=1
                        tally['tight']+=int(left==2+2*right)
    assert tally['graphs'] and tally['bad']
    return sorted(tally.items())


def matrices():
    tests=0
    choices=[]
    for d in product(range(1,11),repeat=4):
        if d[0]+d[3]==d[1]+d[2]:
            continue
        if any(2*max(d[i],d[j])>3*min(d[i],d[j])
               for i,j in ((0,1),(2,3),(0,2),(1,3))):
            continue
        choices.append(d)
        for a,b,c,e in product((0,1,4,27),repeat=4):
            entries=sorted(set((a+c+d[0],a+e+d[1],b+c+d[2],b+e+d[3])))
            assert any(y<=2*x for x,y in zip(entries,entries[1:]))
            tests+=1
    return tests,choices


def networks(choices):
    rng=Random(643701)
    worst=1000
    total=0
    for _ in range(2400):
        k=rng.randint(3,10)
        edges=[(rng.choice((1,2,3,10,100,2**200)),rng.randint(1,10)) for _ in range(k)]
        steps=[]
        for i in range(k-1):
            kind=rng.randrange(3)
            if kind==0:
                d=rng.choice(choices)
                g=(-1,)*4
            elif kind==1:
                d=tuple(rng.randint(2,19) for _ in range(4))
                j=rng.randrange(4)
                g=tuple(1 if m==j else -1 for m in range(4))
            else:
                d=tuple(rng.randint(2,19) for _ in range(4))
                q=rng.randrange(2)
                g=tuple(0 if m in (q,3-q) else -2 for m in range(4))
            steps.append((d,g))
        feasible=[]
        for zz in product(range(2),repeat=k):
            lo=sum(edges[i][z] for i,z in enumerate(zz))
            ex=k
            for i,(d,g) in enumerate(steps):
                j=2*zz[i]+zz[i+1]
                lo+=d[j]
                ex+=g[j]
            feasible.append((lo,2*lo+ex))
        total+=len(feasible)
        runs=[]
        for lo,hi in sorted(feasible):
            if runs and lo<=runs[-1][1]+1:
                runs[-1][1]=max(runs[-1][1],hi)
            else:
                runs.append([lo,hi])
        found=max(hi-2*lo for lo,hi in runs)
        assert found>=max(3,(2*k+4)//5)
        worst=min(worst,found)
    return 2400,total,worst


def windows():
    tests=0
    for a in range(2,12):
        for c in range(1,10):
            for r,d in product(range(c+6),repeat=2):
                if r+d>a+c or 2*r+d>c+5:
                    continue
                for p in (1,2,3,5,6,9,15,25,42,99):
                    start=a+r+p
                    D=1 << (start-1).bit_length()
                    assert 4<=D<=2*a+c-d+2*p+3
                    z=max(a+r,D-2*p-3)
                    assert p<=D-z<=2*p+3
                    assert a<=z-r<=z+d<=2*a+c
                    tests+=1
    return tests


if __name__=='__main__':
    print('physical graph controls',graph_checks(),flush=True)
    count,pool=matrices()
    print('distance tables',len(pool),'tests with row and column costs',count)
    print('chains, assignments, smallest actual excess',networks(pool))
    print('omission windows',windows())
