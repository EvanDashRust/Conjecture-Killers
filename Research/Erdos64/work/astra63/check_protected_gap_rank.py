"""Direct small tests of protected-gap equations and determinant degree."""
from random import Random
from collections import defaultdict


def matching_words(n):
    # canonical name of each pair in order of first appearance
    def gen(first,active,word):
        if first==n and not active:
            yield word
        if first<n:
            yield from gen(first+1,active|{first},word+[first])
        for x in active:
            yield from gen(first,active-{x},word+[x])
    yield from gen(0,set(),[])


def rank(rows):
    B={}
    for r in rows:
        while r:
            p=r&-r
            if p in B:r^=B[p]
            else:B[p]=r;break
    return len(B)


def check(word,n,gaps,rng,stats):
    prefixes=[0]
    for i in word:prefixes.append(prefixes[-1]^(1<<i))
    # Gap 0 will not be chosen for the common color columns.
    gaps=set(gaps)|{0}
    L=[prefixes[i] for i in gaps]
    r=rank(L)
    chosen=[];seen=set();rep={}
    order=sorted(gaps-{0});rng.shuffle(order)
    for i in order:
        a,b=word[i-1:i+1]
        if a==b or a in seen or b in seen:continue
        rep[a]=rep[b]=i;seen.update([a,b]);chosen.append(i)
    k=len(chosen)
    for i in range(n):
        if i not in rep:
            rep[i]=rng.choice([j for j,v in enumerate(word) if i==v])
    kernel=[]
    for x in range(1,1<<n):
        if all((x&h).bit_count()%2==0 for h in L) and rank(kernel+[x])>len(kernel):
            kernel.append(x)
    if not kernel:return
    pts=[0]
    for y in kernel:pts.extend([x^y for x in pts])
    f=[];largest=0
    for x in pts:
        rows=[]
        for i in range(n):
            p=prefixes[rep[i]]
            rows.append(((1<<i)*((x&p).bit_count()%2))^(p*((x>>i)&1)))
        assert all((x&t).bit_count()%2==0 for t in rows)
        matrix=[q^(1<<i) for i,q in enumerate(rows)]
        f.append(int(rank(matrix)==n))
        if not x:continue
        active=[w for w in word if x>>w&1]
        G=defaultdict(list)
        for a,b in zip(active[1::2],active[2::2]+active[:1]):
            G[a].append(b);G[b].append(a)
        color={};part=0
        for a in active:
            if a in color:continue
            stack=[a]
            while stack:
                b=stack.pop()
                if b not in color:
                    color[b]=part
                    stack.extend(G[b])
            part+=1
        for i in range(1,part):
            v=sum(1<<j for j in color if color[j]==i)
            assert all((v&t).bit_count()%2==0 for t in matrix)
            stats['color']+=1
        if f[-1]:
            assert part==1
            largest=max(largest,x.bit_count())
    for j in range(len(kernel)):
        for x in range(len(pts)):
            if x>>j&1:f[x]^=f[x^(1<<j)]
    degree=max(x.bit_count() for x,t in enumerate(f) if t)
    assert degree<=n-k-1
    if k>=r:
        assert largest>=k+1-r
        stats['selection']+=1
    if k==r and k>=1:stats['tight']+=1
    stats['systems']+=1


def main():
    stats=defaultdict(int);rng=Random(81221)
    for n in range(1,5):
        for w in matching_words(n):
            for mask in range(1<<(2*n-1)):
                check(w,n,[i+1 for i in range(2*n-1) if mask>>i&1],rng,stats)
    for n in range(5,11):
        for _ in range(150):
            w=list(range(n))*2;rng.shuffle(w)
            check(w,n,rng.sample(range(1,2*n),rng.randint(1,n)),rng,stats)
    print("Positive-dimensional binary systems",stats['systems'])
    print("Nonbase circuit color vectors tested",stats['color'])
    print("Selection guarantees",stats['selection'])
    print("Including b=r>0",stats['tight'])
    print("No unconditional supply of distinct representatives assumed")


if __name__=="__main__":main()
