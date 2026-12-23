from collections import Counter,defaultdict
from itertools import combinations
import sys
def graph(n,b,c):
    G=[set() for _ in range(4*n)]
    for (u,v),t in zip([(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)],[0,0,0,1,b,c]):
        for i in range(n):
            x,y=u*n+i,v*n+(i+t)%n
            G[x].add(y);G[y].add(x)
    return G
def cycle(G,k):
    def go(path):
        a,v=path[0],path[-1]
        if len(path)==k:return path if a in G[v] else None
        for w in sorted(G[v]):
            if w>a and w not in path:
                chk=go(path+[w])
                if chk:return chk
    for a in range(len(G)):
        chk=go([a])
        if chk:return chk
def bits(U):return sum(1<<v for v in U)
def indices(X):
    while X:
        w=X&-X
        yield w.bit_length()-1
        X^=w
def two(G):
    # RREF with RHS vector coefficients.
    n=len(G);rows=[[bits(G[v]),1<<v] for v in range(n)]
    piv=[]
    for i in range(n):
        k=len(piv);j=next((j for j in range(k,n) if rows[j][0]>>i&1),None)
        if j is None: continue
        piv.append(i);rows[k],rows[j]=rows[j],rows[k]
        for j in range(n):
            if j!=k and rows[j][0]>>i&1:
                rows[j][0]^=rows[k][0];rows[j][1]^=rows[k][1]
    free=tuple(set(range(n))-set(piv))
    if len(free)>14:return ('large-nullity',len(free))
    count=Counter()
    for rhs in [0]+[1<<i for i in range(n)]:
        if any(mask&rhs for _,mask in rows[len(piv):]): continue
        for y in range(1<<len(free)):
            x=bits(free[i] for i in indices(y))
            for i,(ns,mask) in zip(piv,rows):
                if ((ns&x).bit_count()+bool(mask&rhs))%2: x|=1<<i
            if not x: continue
            assert all((bits(G[v])&x).bit_count()%2==(rhs>>v)&1 for v in range(n))
            h=sum((x&bits(G[v])).bit_count() for v in indices(x))//2
            count[h]+=1
    return ('rank',len(piv),'minimum overlap', min(count,default='empty'),'independent',count[0])
def four(G,reps,check=True):
    n=len(G); N=list(map(bits,G)); allV=(1<<n)-1
    closed=[N[v]|1<<v for v in range(n)]
    avoid=[closed[v]|bits(set.union(*(G[w] for w in G[v]))) for v in range(n)]
    ans=Counter();valid=Counter();witness=[]
    def criterion(A,B):
        C=allV^A^B
        work=B
        while work:
            U=work&-work
            part=U
            while U:
                b=(U&-U).bit_length()-1
                U^=1<<b
                for c in indices(N[b]&C):
                    new=N[c]&B&~part
                    U|=new;part|=new
            if part.bit_count()%2:return False
            work^=part
        return True
    def brute(A,B):
        x,y=set(indices(A)),set(indices(B))
        C=set(range(n))-x-y
        def match(Y,L):
            if not Y:return True
            b=min(Y)
            for c in G[b]&L:
                for d in G[c]&Y-{b}:
                    if match(Y-{b,d},L-{c}):return True
            return False
        return match(y,C)
    def test(A,B,R,f,skip):
        r=A.bit_count()
        if 2*n<11*r-3*bool(skip):return
        if (r%2==bool(skip)) and r>=4:
            ans[r]+=1
            good=criterion(A,B)
            if check:assert good==brute(A,B)
            if good:
                valid[r]+=1
                if not witness:witness.append((list(indices(A)),f, skip))
        while R:
            v=(R&-R).bit_length()-1;R^=1<<v
            test(A|1<<v,B|N[v],R&~avoid[v],f,skip)
    for f in reps:
        for skip in [0]+[1<<x for x in sorted(G[f])]:
            A=1<<f;B=N[f]^skip
            R=allV&~closed[f]
            for b in indices(B): R&=~closed[b]
            test(A,B,R,f,skip)
    return dict(ans),dict(valid),witness
if __name__=="__main__":
    for n in map(int,sys.argv[1:]):
        for b in range(n):
            for c in range(n):
                G=graph(n,b,c)
                if any(cycle(G,k) for k in [3,4,5,6,8]):continue
                print('Cyclic',n,b,c, 'C7',cycle(G,7), 'C16',cycle(G,16))
                print(two(G));print(four(G,range(0,len(G),n)))
                break
            else:continue
            break
