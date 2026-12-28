"""Independent enumeration of small four-poles by suppressing their four ports."""
from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter
def cubic(k):
    def rec(ds,E):
        i=next((j for j,d in enumerate(ds) if d>0),None)
        if i is None:
            yield tuple(E);return
        for ends in combinations_with_replacement((x for x in range(i+1,k) if ds[x]),ds[i]):
            a=list(ds);a[i]=0
            for x in ends:a[x]-=1
            if min(a)<0:continue
            yield from rec(a,E+[(i,j) for j in ends])
    used=set()
    for e in rec([3]*k,[]):
        if e in used:continue
        for p in permutations(range(k)):
            used.add(tuple(sorted((min(p[x],p[y]),max(p[x],p[y])) for x,y in e)))
        yield e

def proper(k,G):
    for i in range(k+4):
        seen={i};todo=[(i+1)%(k+4)]
        seen.update(todo)
        for u in todo:
            for v in G[u]-seen:seen.add(v);todo.append(v)
        if len(seen)!=k+4:return False
    for mask in range(1,1<<k):
        if sum(not(mask>>y&1) for i in range(k) if mask>>i&1 for y in G[i])<3:return False
    def forbidden(r,path):
        if len(path) in (4,8) and r in G[path[-1]]:return True
        if len(path)>=8:return False
        return any(forbidden(r,path+[x]) for x in G[path[-1]] if x>r and x not in path)
    if any(forbidden(r,[r]) for r in range(k)):return False
    return True

def expand(k,e,selection):
    G=[set() for _ in range(k+4)]
    q=k
    for i,(u,v) in enumerate(e):
        for j in range(selection.count(i)):
            G[u].add(q);G[q].add(u)
            u=q;q+=1
        if v in G[u]:return None
        G[u].add(v);G[v].add(u)
    assert list(map(len,G))==[3]*k+[2]*4
    if proper(k,G):return G

def spectrum(G,k):
    def walks(u,v,block):
        if u==v:
            yield block;return
        for x in G[u]-block:yield from walks(x,v,block|{x})
    for v in range(k+1,k+4):
        a,b=({k+1,k+2,k+3}-{v})
        prices=set()
        for p in walks(k,v,{k,a,b}):
            for s in walks(a,b,p-{b}):
                prices.add(len(s)-2)
        yield sorted(prices)

def run():
    for k in (2,4,6):
        counts=Counter()
        for e in cubic(k):
            counts['skeletons']+=1
            for S in combinations_with_replacement(range(len(e)),4):
                G=expand(k,e,S)
                if not G:continue
                counts['shores']+=1
                for gaps in spectrum(G,k):
                    if gaps:
                        d=min((j-i for i,j in zip(gaps,gaps[1:])),default=99)
                        assert d<=2,(k,e,S,gaps)
                        counts['step '+str(d)]+=1
                        if gaps[1]-gaps[0]>2:counts['first gap large']+=1
                    else:counts['infeasible']+=1
        print('Order',k+4,sorted(counts.items()))
    G=expand(6,((0,1),(0,2),(0,3),(1,2),(1,4),(2,5),(3,4),(3,5),(4,5)),(0,0,5,5))
    assert G is not None
    values=list(spectrum(G,6))
    assert values==[[2,5,6,7],[7,8],[7,8]]
    print('Ports',list(range(6,10)),'match 6 with 7,8,9 respectively',values)
if __name__=='__main__':
    assert __debug__
    run()
