"""Elementary controls for the diameter cuts, prefix recursion, walks, and sums."""
from random import Random
from itertools import product, combinations
from math import gcd
rng=Random(619)

def forest():
    # Node format is (full prices, units on a maximizing route, ordered children)
    def make(depth):
        if not depth or rng.randrange(5)==0:
            d=rng.randrange(1,8); p=rng.randrange(d,d+16)
            return ({d,p},p,[])
        kids=[make(depth-1) for _ in range(rng.randrange(1,4))]
        u=rng.randrange(5)
        Y={u}
        for A,_,_ in kids:Y={a+b for a in Y for b in A}
        Y.add(rng.randint(1,max(Y)))
        return Y,u,kids
    steps=cuts=fills=0
    for _ in range(150):
        root=make(4)
        p=max(root[0])
        D=rng.randrange(1,20)
        bill=[D]
        order=[]
        def push(v):
            a,u,kids=v
            if max(a)<=D:return
            big=[]
            b=u
            for w in kids:
                if max(w[0])>D:
                    big.append(w);push(w);b+=min(w[0])
                else:b+=max(w[0])
            order.append((v,big))
            bill.append(b)
        push(root)
        A={};front=[(0,{0})]
        for v,kids in order:
            for w in kids:A.pop(id(w))
            A[id(v)]=v[0]
            B={0}
            for row in A.values():B={x+y-min(row) for x in B for y in row}
            L=max(B)
            assert 0<=L-front[-1][0]<=max(bill)
            assert {p-L+i for i in B}<=root[0]
            front.append((L,B))
            steps+=1
            s=rng.randrange(L+1)
            old=s;partial=0;budget=[]
            for row in A.values():
                d=min(row);q=min(s,max(row)-d)
                partial+=int(d<q+d<max(row))
                budget.append((row,d,q))
                s-=q
            assert partial<=1 and s==0
            C={0}
            for row,d,q in budget:C={x+y-d for x in C for y in row if y<=d+q}
            assert C<=B and max(C)<=old
            assert len(C)-1>=sum(sum(y<=d+q for y in row)-1 for row,d,q in budget)
            fills+=1
        W=max(bill+[min(root[0])])
        for z in range(p+1):
            L=max(q for q,B in front if q<=z)
            assert 0<=z-L<=W
            cuts+=1
    return steps,cuts,fills

def walk():
    # For prescribed dense increments, realize a long middle walk and
    # verify the charging rule even for colliding endpoint choices.
    examples=paths=targeted=0
    for H in range(2,16):
        for _ in range(35):
            C=sorted(set([H]+[j for j in range(1,H) if rng.randrange(3)]))
            if len(C)<H/3:continue
            sums={}
            for i,j in product(C,repeat=2):sums.setdefault(i+j,[]).append((i,j))
            f=max(sums,key=lambda i:len(sums[i]))
            reps=sums[f]
            assert len(reps)*(2*H-1)>=len(C)**2
            v=(12*H+len(C)-1)//len(C)
            g=gcd(*C)
            T=(v+3)*H+g*rng.randrange(4*H//g+1)
            W=T-f
            start=1
            end=start+T
            t=2*end+5
            b=t-end
            mids=[H]*(W//H-v)
            rest=W-sum(mids)
            witness={0:[]}
            for z in range(1,rest+1):
                for c in C:
                    if z-c in witness:
                        trial=witness[z-c]+[c]
                        if z not in witness or len(trial)<len(witness[z]):witness[z]=trial
            assert rest in witness and len(witness[rest])<=2*v+1
            mids+=witness[rest]
            Y={start,b}
            for z in range(start+1,end):
                r=0 if _%5==0 else rng.randrange(6)
                if r<=2:Y.add(z)
                if 2<=r<=4:Y.add(t-z)
            Z={z for z in range(start,end+1) if z not in Y and t-z not in Y}
            hits={}
            for c0,c1 in reps:
                x=start
                for j,c in enumerate([c0]+mids+[c1]):
                    last=j==len(mids)+1
                    assert x in Y and x+c<=end
                    if last or x+c not in Y:
                        if last:
                            assert x+c==end and b in Y
                            key=('last',c)
                        elif x+c in Z:key=('hole',j,x+c)
                        else:
                            assert t-x-c in Y and x+(t-x-c)==t-c
                            key=('first',c) if j==0 else ('internal',j,x)
                        assert key not in hits
                        hits[key]=1
                        break
                    x+=c
                paths+=1
            assert len(hits)==len(reps)
            targeted+=sum(key[0]=='last' for key in hits)
            examples+=1
    return examples,paths,targeted

def final():
    prices=dyads=0
    for T in range(12,157):
        s=T//8
        first=(T+3)//4
        for _ in range(8):
            B=set(range(T+1))-set(rng.sample(range(T+1),s//3))
            U=set(rng.sample(range(s+1),s//2+1))
            for v in range(first,T+1):
                assert any(v-b in B for b in U)
                prices+=1
        for extra in range(T//8+1):
            assert any(first+extra<=1<<j<=T+extra for j in range(2,10))
            dyads+=1
    return prices,dyads

if __name__=="__main__":
    print("diameter cuts: steps, targets, fills",forest())
    print("walk families, represented paths, endpoint charges",walk())
    print("third-term placements and dyadic windows",final())
    print("PASS arithmetic and abstract menu tests only")
