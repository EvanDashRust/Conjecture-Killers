"""Finite controls for delayed column pairing and the row order conclusion."""
from itertools import product
from random import Random
from collections import defaultdict
from check_protected_gap_rank import rank


def check(rows,columns,gaps,stats):
    p,q=len(rows),len(columns)
    n=sum(map(len,rows))
    W=[i for row in rows for i in row]
    U=[sum(1<<i for i in row) for row in rows]
    V=[sum(1<<i for i in col) for col in columns]
    r=rank(U+V)-q
    marked={}
    for k in gaps:
        j=sum(map(len,rows[:k]))
        marked[W[j-1]]=j
        marked[W[j]]=j
    if len(marked)!=2*len(gaps):return
    omit=[]
    for col in columns:
        left=[i for i in col if i not in marked]
        if not left:return
        omit.append(left[0])
    free=sorted(set(range(n))-set(omit))
    T=[];basis=[]
    for i in range(1,1<<n):
        if all((i&x).bit_count()%2==0 for x in U+V):
            if rank(T+[i])>len(T):T.append(i)
    for i in free:
        col=next(col for col in columns if i in col)
        z=next(j for j in col if j in omit)
        basis.append((1<<i)|(1<<z))
    d=len(basis)
    assert len(T)==d-r
    if not T:return
    pts=[0]
    for i in T:pts.extend([v^i for v in pts])
    masks={i:sum(1<<v for v in W[:marked.get(i,W.index(i))])for i in free}
    good=[];mx=0
    for x in pts:
        A=[]
        for i in free:
            f=masks[i]
            form=((1^((x&f).bit_count()&1))<<i)^(f*((x>>i)&1))
            row=sum(((form&v).bit_count()%2)<<j for j,v in enumerate(basis))
            A.append(row)
        ok=rank(A)==d
        good.append(int(ok))
        if not x:continue
        pos=[i for i in W if x>>i&1]
        adj={v:[] for v in pos}
        for word in [pos[1:]+pos[:1]]+[[i for i in col if x>>i&1] for col in columns]:
            assert not len(word)%2
            for a,b in zip(word[::2],word[1::2]):
                adj[a].append(b);adj[b].append(a)
        hits=set();todo=pos[:1]
        while todo:
            a=todo.pop()
            if a not in hits:hits.add(a);todo+=adj[a]
        if ok:
            assert len(hits)==len(pos)
            mx=max(mx,len(pos))
        elif len(hits)<len(pos):
            v=set(pos)-hits
            bits=sum(1<<j for j,i in enumerate(free) if i in v)
            assert bits
            assert all((a&bits).bit_count()%2==0 for a in A)
            stats["disconnected"]+=1
    for i in range(len(T)):
        for j in range(len(pts)):
            if j>>i&1:good[j]^=good[j^(1<<i)]
    deg=max(i.bit_count() for i,v in enumerate(good) if v)
    assert deg<=d-len(gaps)-1
    if len(gaps)>=r:
        assert mx>=len(gaps)+1-r
        stats["guarantees"]+=1
    stats["cases"]+=1


def main():
    rng=Random(48971)
    stats=defaultdict(int)
    for n in range(4,12):
        for _ in range(180):
            p=rng.randint(1,n//2);q=rng.randint(1,n//2)
            r=[2]*p;c=[1]*q
            for i in range(n-2*p):r[rng.randrange(p)]+=1
            for i in range(n-q):c[rng.randrange(q)]+=1
            order=rng.sample(range(n),n)
            rows=[list(range(sum(r[:i]),sum(r[:i+1]))) for i in range(p)]
            cols=[order[sum(c[:i]):sum(c[:i+1])] for i in range(q)]
            gaps=[i for i in range(1,p)if rng.randrange(10)<8]
            check(rows,cols,gaps,stats)
    for k,v in sorted(stats.items()):print(k,v)
    print("No claim that the exposed-contact test is necessary for an insertion")


if __name__=="__main__":main()
