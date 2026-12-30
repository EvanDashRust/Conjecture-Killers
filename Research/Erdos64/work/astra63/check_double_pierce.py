"""Ordered pattern labels and two simultaneous four-port insertions."""
from itertools import combinations, permutations, product

def shuffles(x,y):
    if not x or not y:
        yield [(a,) for a in x+y]
        return
    for s in shuffles(x[1:],y):yield [(x[0],)]+s
    for s in shuffles(x,y[1:]):yield [(y[0],)]+s
    if x[0][1]==y[0][1] and x[0][1] in 'ab':
        for s in shuffles(x[1:],y[1:]):yield [(x[0],y[0])]+s

def configurations(word,n):
    rank={p:k for k,col in enumerate(word) for p in col}
    if rank[0,'x']>=rank[1,'x']:return None
    def cmp(a,b):
        i=min(a[0],b[0])
        j=max(a[0],b[0])
        r=rank[0 if a[0]==i else 1,a[1]]
        s=rank[0 if b[0]==i else 1,b[1]]
        return (r>s)-(r<s)
    things=list(product(range(n),'xyab'))
    d={v:sum(cmp(v,u)>0 for u in things) for v in things}
    if any(cmp(a,b)!=(d[a]>d[b])-(d[a]<d[b]) for a in things for b in things):return None
    return d

def can(d,i,j,s):
    for a,b in product('ab',repeat=2):
        if d[i,a]==d[j,b]:continue
        base=[(q,k) for q in [i,j,s] for k in 'xy']+[(i,a),(j,b)]
        base.sort(key=d.get)
        for t,u in combinations(range(len(base)-1),2):
            if u==t+1:continue
            req={base[k] for k in (t,t+1,u,u+1)}
            if (i,a) not in req or (j,b) not in req:continue
            rem=req-{(i,a),(j,b)}
            if {p[0] for p in rem}!={i,j}:continue
            first={p[0] for p in base[t+1:u+1]}
            second={p[0] for p in base[u+1:]+base[:t+1]}
            if {i,j}<=first or {i,j}<=second:return True
    return False

def test(n):
    total=0;bad=[]
    for v in permutations('xyab'):
        if v.index('x')>v.index('y') or v.index('a')>v.index('b'):continue
        for word in shuffles([(0,i) for i in v],[(1,i) for i in v]):
            d=configurations(word,n)
            if not d:continue
            total+=1
            if not any(can(d,i,j,s) for i,j,s in permutations(range(n),3)):
                bad.append(word)
    print(n,total,len(bad))
    for a in bad[:6]:print(a)
if __name__=='__main__':
    test(3);test(4);test(5)
