"""Direct finite circuit checks for rank_payment.md. No dependencies."""
from itertools import product

def chords(slots):
    if not slots:
        yield ()
        return
    for j in range(1,len(slots)):
        for rest in chords(slots[1:j]+slots[j+1:]):
            yield ((slots[0],slots[j]),)+rest

def trace(M,choice):
    # Identify the exterior arc leaving each occurrence by its position.
    # New pairings join two such arc indices. Count resulting components.
    size=2*len(M)
    parent=list(range(size))
    def root(a):
        while parent[a]!=a:
            a=parent[a]
        return a
    n=size
    for (i,j),state in zip(M,choice):
        a,b,d,e=(i-1)%size,i,(j-1)%size,j
        for u,v in [((a,b),(d,e)),((a,d),(b,e)),((a,e),(b,d))][state]:
            u,v=root(u),root(v)
            if u!=v:
                parent[u]=v
                n-=1
    return n

def rank(rows):
    B={}
    for x in rows:
        while x:
            p=x&-x
            if p in B:x^=B[p]
            else:
                B[p]=x
                break
    return len(B)

def matrix(M):
    return [sum(1<<j for j,(u,v) in enumerate(M) if (a<u<b)!=(a<v<b)) for a,b in M]

def exhaustive(mx):
    words=switched=extensions=0
    for m in range(1,mx+1):
        for M in chords(tuple(range(2*m))):
            words+=1
            A=matrix(M)
            H=[a | (1<<i) for i,a in enumerate(A)]
            for z in product(range(3),repeat=m):
                active=sum(1<<i for i,k in enumerate(z) if k)
                rows=[(A[i] | ((k==1)<<i))&active for i,k in enumerate(z) if k]
                assert trace(M,z)==1+len(rows)-rank(rows)
                switched+=1
            for B in range(1<<m):
                if any(A[i]&B for i in range(m) if B>>i&1): continue
                X={i for i in range(m) if B>>i&1}
                for j in range(m):
                    if rank(H[i] for i in X|{j})>len(X):X.add(j)
                assert len(X)==rank(H)
                assert trace(M,[1 if i in X else 2 for i in range(m)])==1
                extensions+=1
    print("Double occurrence words:",words,"switches:",switched,"independent-set extensions:",extensions)

def clique(mx):
    examples=0
    for m in range(1,mx+1):
        M=tuple((i,i+m) for i in range(m))
        rows=[z for z in product(range(3),repeat=m) if trace(M,z)==1]
        assert all(z.count(1)<=1 for z in rows)
        for c in (3,5,7,11,19):
            q=(c+1)//2
            prices=((0,2),(c-1,c),(q-1,q))
            totals=set()
            for z in rows:
                T={0}
                for k in z:T={x+y for x in T for y in prices[k]}
                totals.update(T)
            assert min(totals)==0
            assert min(t for t in totals if t%2)==c
            assert max(totals)==c+(m-1)*q
            examples+=1
    print("Abstract clique examples:",examples)

if __name__=="__main__":
    exhaustive(5)
    clique(8)
