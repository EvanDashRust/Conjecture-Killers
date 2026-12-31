"""Separate finite replay for rounded_four.md. Requires z3-solver."""
from itertools import combinations
from functools import lru_cache
from z3 import Int, Solver, If, And, Or, Implies, Sum, unsat

B=set()
for j in range(2,13):
    d=2**j
    B.add(d)
    B.update(x for x in range(d//2+1,d+1) if 3*x<2*d)
def price(x):
    return x or 1
def costs(x):
    return 2 if x==0 else 1
def touching(a,b):
    return frozenset([a,b]) in [{0,1},{0,2}]

def windows():
    # Enumerate the two-pole ladder on the actual line coordinates.
    tab={}
    for w in [6,18]:
        minima=[[99]*5 for _ in range(11)]
        count=0
        V=[]
        for x in range(-35,-12):
            for y in range(20,45):
                for p in [0,1,2,3]:
                    if y-x-price(p)>=62-w and y-x+price(p)<=63 and 0<=x+y<=18:
                        V.append((x,y,p))
        V.sort(key=lambda t:t[0]+t[1])

        def allowed(x,y):
            l,r,p=x;u,v,q=y
            if l==u or r==v:
                if l==u and r==v or not touching(p,q):return False
            c=abs(l-u)+abs(r-v);k=price(p)+price(q)
            if c+k in B:return False
            return (l-u)*(r-v)<=0 or c<=k
        links=[]
        for i,X in enumerate(V):
            links.append(sum(1<<j for j in range(i+1,len(V))
                             if sum(V[j][:2])-sum(X[:2])<=max(6,w-1) and allowed(X,V[j])))
        def sub(A,J,sumw):
            nonlocal count
            count+=1
            C=[x+y for x,y,p in A];D=[y-x for x,y,p in A];P=[price(p) for x,y,p in A]
            def table(Z):
                a=[z-p for z,p in zip(Z,P)]
                b=[z+p for z,p in zip(Z,P)]
                return max(b)-min(a),max(a)-min(b),min(max(a)-min(a),max(b)-min(b))
            r,h,t=table(C)
            s,v,_=table(D)
            assert sumw<=10
            minima[sumw]=[min(u,l)for u,l in zip(minima[sumw],(s,h,v,r,t))]
            while J:
                bit=J&-J;J^=bit
                i=bit.bit_length()-1
                sub(A+[V[i]],J&links[i],sumw+costs(V[i][2]))
        for i,x in enumerate(V):
            if sum(x[:2])<2:sub([x],links[i],costs(x[2]))
        tab[w]=minima
        print('direct-coordinate width',w,count,minima[1:],flush=True)
    return tab

def smt(tab):
    def var(name):
        return [Int(name+str(i)) for i in range(5)]
    Q,W,S,D,V,R,T,A,G=[var(t) for t in ("q","w","s","delta","v","r","t","gtype","gap")]
    sol=Solver()
    sol.add(Sum(Q)>=31,Sum(G)==342)
    for i in range(5):
        j=(i+1)%5;k=(i+2)%5
        sol.add(1<=Q[i],Q[i]<=10,1<=W[i],W[i]<=18,S[i]<=1+W[i])
        sol.add(W[i]+W[k]<=16)
        for q in range(1,11):
            sol.add(Implies(Q[i]==q, And(*[t[i]>=w for t,w in zip([S,D,V,R,T],tab[18][q])])))
        sol.add(Implies(And(Q[i]==6,W[i]<=6),And(*[t[i]>=w for t,w in zip([S,D,V,R,T],tab[6][6])])))
        sol.add(Or(And(A[i]==1,G[i]>=46,G[i]<=61),And(A[i]==2,G[i]>=80,G[i]<=91),
                   And(A[i]==3,G[i]>=110,G[i]<=158)))
        sol.add(Implies(A[i]==2,D[i]+D[j]<=-1),Implies(A[i]==3,W[i]+W[j]<=16))
        sol.add(Implies(And(A[i]==1,A[j]==1),And(W[i]+W[k]>=S[i]+S[k]-1+W[j],
                   W[j]+R[i]+R[k]<=17)))
        sol.add(Implies(A[i]+A[j]==3,D[i]+V[j]+D[k]<=-1))
    off=Sum([If(And(A[i-1]==2,A[i]==2),D[i],If(Or(A[i-1]==2,A[i]==2),T[i],R[i])) for i in range(5)])
    sol.add(Sum([If(t==1,44,If(t==2,86,108))for t in A])+off<=342)
    sol.add(Sum([If(t==1,63,If(t==2,85,342))for t in A])-off>=342)
    assert sol.check()==unsat
    print('five-cluster integer model unsatisfiable',flush=True)

if __name__=="__main__":
    smt(windows())

def circular(m,noHH=False):
    a=(m+1)//4
    choices=[]
    for x in range(m):
        for d in range(2,m//2+1):
            for p in (0,1,2,3):
                if p==1 and noHH:continue
                L=price(p)
                if d<=L or (m==171 and d<2*a-L):continue
                if L+d in B or L+m-d in B:continue
                choices.append((x,(x+d)%m,p))
    def valid(F):
        cost=0;occ={}
        for x,y,p in F:
            cost+=price(p)
            occ.setdefault(x,[]).append(p)
            occ.setdefault(y,[]).append(p)
        for x in occ:
            if len(occ[x])>2:return False
            if len(occ[x])==2 and not touching(*occ[x]):return False
        if len(F)==2 and len(occ)==2:return False
        V=sorted(occ)
        for seed in [0,1]:
            h=seed;length=cost
            E={x:set()for x in V}
            for x,y,p in F:E[x].add(y); E[y].add(x)
            for i,x in enumerate(V):
                if h and len(occ[x])==2:break
                if len(occ[x])==1:h^=1
                if h:
                    y=V[(i+1)%len(V)]
                    length+=(y-x)%m
                    E[x].add(y);E[y].add(x)
            else:
                if length in B:
                    seen=set();stack=[V[0]]
                    while stack:
                        x=stack.pop()
                        if x not in seen:seen.add(x);stack.extend(E[x])
                    if len(seen)==len(V):return False
        return True
    @lru_cache(None)
    def pair(d,p,x,e,q):
        return valid(((0,d,p),(x,(x+e)%m,q)))
    def compatible(v,w):
        a,b,p=v;c,d,q=w
        return pair((b-a)%m,p,(c-a)%m,(d-c)%m,q)
    rank=(9 if m==43 else 11)-noHH
    stats=0
    for first in choices:
        if first[0]!=0:continue
        W=[s for s in choices if s[2]>=first[2] and compatible(first,s)]
        W.sort(key=lambda t:t[2])
        E=[sum(1<<j for j,s in enumerate(W) if compatible(v,s))for v in W]
        @lru_cache(None)
        def color(S):
            score=0
            while S:
                K=S
                y=0
                while K:
                    j=(K&-K).bit_length()-1
                    y=max(y,costs(W[j][2]))
                    S^=1<<j
                    K&=S&~E[j]
                score+=y
            return score
        def branch(F,A,z):
            nonlocal stats
            stats+=1
            assert z<=rank
            while A and z+color(A)>rank:
                e=A&-A;A^=e;i=e.bit_length()-1;w=costs(W[i][2])
                if z+w+color(A&E[i])<=rank:continue
                if all(valid(s+(W[i],))for k in range(2,len(F)+1) for s in combinations(F,k)):
                    branch(F+(W[i],),A&E[i],z+w)
        branch((first,),(1<<len(W))-1,costs(first[2]))
    print('independent angular check m, noHH, cap, records, calls',m,noHH,rank,len(choices),stats,flush=True)
if __name__=="__main__":
    for m in [43,171]:
        for noHH in [False,True]:circular(m,noHH)
