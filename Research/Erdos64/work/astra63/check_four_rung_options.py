"""Check the eight-terminal table and the laminar chain count."""
from itertools import permutations
from collections import Counter

def matchings(X):
    if not X:
        yield ()
        return
    for j in range(1,len(X)):
        for M in matchings(X[1:j]+X[j+1:]):
            yield ((X[0],X[j]),)+M

def table(k):
    # L,U are 0,1 and R,V are k+2,k+3
    for sel in range(1<<k):
        if sel.bit_count()%2:continue
        A=[0]+[j+2 for j in range(k) if sel>>j&1]+[k+2]
        B=[1]+[j+2 for j in range(k) if not sel>>j&1]+[k+3]
        yield tuple(zip(A[::2],A[1::2]))+tuple(zip(B[::2],B[1::2]))

def pinching(M,P):
    mate={x:y for e in M for x,y in (e,e[::-1])}
    for a,b in P:
        if mate[a]==b:return len(mate)==2
        x,y=mate.pop(a),mate.pop(b)
        mate[x]=y
        mate[y]=x
    raise AssertionError

def connected(M,P):
    verts={x for e in M for x in e}
    active={next(iter(verts))}
    while True:
        extra={v for e in M+P if set(e)&active for v in e}
        if extra<=active:break
        active|=extra
    return active==verts

def laminar(M):
    return not any(a<c<b<d for a,b in M for c,d in M)

def chains(M):
    children={e:[] for e in M}; roots=set(M)
    for a,b in M:
        outer=[(x,y) for x,y in M if x<a<b<y]
        if outer:
            u=min(outer,key=lambda t:t[1]-t[0])
            children[u].append((a,b))
            roots.remove((a,b))
    leaves=sum(not children[t] for t in M)
    stack=list(roots);G=[]
    while stack:
        v=stack.pop()
        branch=[]
        while len(children[v])==1:
            branch.append(v)
            v=children[v][0]
        stack.extend(children[v])
        G.extend(branch[i:i+4] for i in range(0,len(branch)-3,4))
    pts=set()
    for g in G:
        for t in range(2):
            a,b=sorted((g[0][t],g[-1][t]))
            assert not pts&set(range(a,b+1))
            pts.update(range(a,b+1))
    assert 4*len(G)>=len(M)-8*leaves
    assert 5*max(4*len(G),2*leaves)>=len(M)

def all_laminar(start,n):
    if n==0:
        yield ()
        return
    for i in range(n):
        for L in all_laminar(start+1,i):
            for R in all_laminar(start+2*i+2,n-i-1):
                yield ((start,start+2*i+1),)+L+R

def main():
    for k in (2,4,6):
        C=Counter()
        for M in matchings(tuple(range(k+4))):
            hit=0
            for P in table(k):
                ok=pinching(M,P)
                assert ok==connected(M,P)
                hit+=ok
            C[hit]+=1
        if k>=4:assert not C[0]
        print("Two lists of size",k,"outside pairings",sum(C.values()),
              "number of working choices and multiplicity",sorted(C.items()))
    count=0
    for n in range(1,10):
        for M in all_laminar(0,n):
            assert laminar(M)
            chains(M)
            count+=1
    print("Laminar matchings through nine pairs checked",count)
    print("No linear theorem for unrestricted permutations tested")

if __name__=="__main__":main()
