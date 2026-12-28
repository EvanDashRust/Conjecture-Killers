"""Small checks for positive_cross.md. Run with python -B, assertions enabled.

The templates are test cases. We do not need an isomorphism census. Edges
between named ports and their orderings are physical. No fake completion
edge is included in any test of cycles.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

def paths(g,x,y,avoid=()):
    def grow(a,seen):
        if a==y:
            yield len(seen)-1
            return
        for b in g[a]-seen-set(avoid):
            yield from grow(b,seen|{b})
    return list(grow(x,{x}))

def binary(g,omitted=None):
    # Connectivity after deleting each vertex (or the specified set).
    def connected(ex):
        left=set(g)-set(ex)
        if not left: return True
        w=[left.pop()]
        while w:
            z=w.pop()
            t=g[z]&left
            w+=list(t)
            left-=t
        return not left
    if omitted is not None:
        return connected(omitted)
    return all(connected({v}) for v in g)

def samples(n, prefix=False):
    """Increasing degree buckets. Nominated ports are singleton buckets."""
    g={v:set() for v in range(n)}
    def bad(a,b):
        def extend(v,used):
            if v==b: return len(used) in (4,8)
            if len(used)>=8: return False
            return any(extend(x,used|{x}) for x in g[v]-used)
        return extend(a,{a})
    def options(groups,needed):
        if not needed:
            yield []
        elif groups:
            for j in range(min(needed,len(groups[0]))+1):
                for rest in options(groups[1:],needed-j):
                    yield groups[0][:j]+rest
    def grow(i):
        if i==n:
            yield g
            return
        missing=target[i]-len(g[i])
        candidates={}
        for j in range(i+1,n):
            if len(g[j])>=target[j]: continue
            if prefix and ((i,j) in [(1,2),(3,4)] or i==0 and j>2):continue
            key=(target[j],tuple(sorted(g[j])),j if prefix and j<=4 else None)
            candidates.setdefault(key,[]).append(j)
        for neigh in options(list(candidates.values()),missing):
            added=[]
            for j in neigh:
                if bad(i,j):break
                g[i].add(j)
                g[j].add(i)
                added.append(j)
            else:
                if all(target[v]-len(g[v])<=n-1-i for v in range(i+1,n)):
                    yield from grow(i+1)
            for j in added:
                g[i].remove(j)
                g[j].remove(i)
    if prefix:
        def targets():
            for r,s in combinations_with_replacement(range(3,n),2):
                for t,u in combinations_with_replacement(range(2,n),2):
                    for rest in combinations_with_replacement(range(2,n),n-5):
                        if rest.count(2)<=1:
                            yield (2,r,s,t,u)+rest
        targets0=targets()
    else:
        targets0=combinations_with_replacement(range(2,n),n)
    for target in targets0:
        if sum(target)%2 or target.count(2)>4: continue
        if sum(d*(d-1) for d in target)>n*(n-1): continue
        yield from grow(0)

def hosts():
    log=Counter()
    for n in range(4,10):
        for g in samples(n):
            if not binary(g):continue
            small={v for v in g if len(g[v])==2}
            data={}
            for x,y in combinations(g,2):
                l=paths(g,x,y)
                data[x,y]=data[y,x]=min(l),max(l)
            log['hosts']+=1
            for q in combinations(g,4):
                if not small<=set(q):continue
                for x,xp in combinations(q,2):
                    a,b=sorted(set(q)-{x,xp})
                    gains=[]
                    for i,j in product((x,xp),(a,b)):
                        d,M=data[i,j]
                        gains.append(M-2*d)
                    log['ordered partitions']+=1
                    assert max(gains)>0,(g,q,x,xp,gains)
                    if max(gains)==1: log['best gain one']+=1
                    if not xp in g[x] and not b in g[a]:
                        log['neither side adjacent']+=1
                    if x in small and xp in g[x] and xp in small:
                        log['adjacent bivalents']+=1
                    if any(v not in small for v in q): log['high nominees']+=1
                    for y in (a,b):
                        if x not in small:continue
                        if not binary(g,(x,y)):
                            log['two deletion components']+=1
                            # At least one of the through routes from x
                            # to y or y to x' must improve.
                            d,M=data[x,y]
                            e,B=data[xp,y]
                            assert M>2*d or B>2*e
                        elif data[x,y][0]<=2:
                            log['short with connected deletion']+=1
                            assert data[x,y][1]>2*data[x,y][0]
    return sorted(log.items())

def first_step():
    log=Counter()
    for n in range(5,10):
        for g in samples(n,True):
            # 0 is the fixed root. The cell has ports 1,2 -> 3,4.
            cell={v:adj-{0} for v,adj in g.items() if v}
            cap={i:set(adj) for i,adj in cell.items()}
            for i,j in [(1,2),(3,4)]:
                cap[i].add(j)
                cap[j].add(i)
            if not binary(cap):continue
            def sep(ex):
                return not any(paths(cell,i,j,ex)
                               for i in {1,2}-set(ex) for j in {3,4}-set(ex))
            if any(sep(ex) for ex in combinations(cell,2)
                   if ex not in [(1,2),(3,4)]):continue
            log['cells']+=1
            spare=any(len(g[v])==2 for v in g if v>=5)
            clean=[paths(g,0,i,{7-i}) for i in (3,4)]
            f=[min(v) for v in clean]
            F=[max(v) for v in clean]
            U=[max(paths(g,0,i)) for i in (3,4)]
            phi=max(U)+min(F)-2*sum(f)
            psi=sum(U)-2*sum(f)
            O=min(phi,psi-1)
            if spare:
                log['with spare']+=1
                log['O='+str(O)] +=1
                assert O>=-1 and psi>=1,(g,f,F,U,O)
            else:
                assert O>=2,(g,f,F,U,O)
    return sorted(log.items())

def cell_equalities():
    log=Counter()
    for case,E in enumerate(['av vy ya vc yd bc bd','dy yk kd ay kb ac bc'],1):
        g={x:set() for x in set(E)-{' '}}
        for u,v in E.split():
            g[u].add(v);g[v].add(u)
        assert 3 in paths(g,'c','d')
        assert any(not any(t in g[s] for s,t in combinations(g[v],2)) for v in 'cd')
        if {'a','b'}<=g['c']:assert 3 in paths(g,'a','b')
        A={}
        for i in 'cd':
            for j in 'ab':
                other='b' if j=='a' else 'a'
                proper=paths(g,i,j,{other,'d' if i=='c' else 'c'})
                clean=paths(g,i,j,{other})
                allL=paths(g,i,j)
                A[i,j]=(min(proper),max(clean),max(allL))
        assert tuple(A.values())==(
            ((2,3,5),(1,4,5),(2,3,5),(1,4,5)) if case==1 else
            ((1,1,5),(1,1,5),(2,3,5),(2,3,5)))
        for m,start in product(range(2,130),'cd'):
            arm={i:(m,2*m-2) if i==start else (1,1) for i in 'cd'}
            f,F,U=([op(arm[i][int(k>0)]+A[i,j][k] for i in 'cd') for j in 'ab']
                       for k,op in enumerate([min,max,max]))
            phi=max(U)+min(F)-2*sum(f)
            psi=sum(U)-2*sum(f)
            log['arm assignments']+=1
            if min(phi,psi-1)<=-1:log['exceptional']+=1
            assert (min(phi,psi-1)<=-1)==(case==2 and m==2 and start=='c')
    return sorted(log.items())

if __name__=='__main__':
    print('equality cells',cell_equalities(),flush=True)
    print('hosts',hosts(),flush=True)
    print('first interval',first_step(),flush=True)
