"""Direct normal short partitions, the forest test, and the modulus-3 test."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from check_full_partition import catalogue, subsets, trees

assert __debug__
stats=Counter()


def tables(n,E):
    m=len(E)
    full=(1<<m)-1
    odd=[]
    used=[]
    md=[]
    bivalent=[]
    payments=[]
    for S in range(full+1):
        d=[0]*n
        tag=list(range(n))
        for i,(x,y) in enumerate(E):
            if S>>i&1:
                d[x]+=1
                d[y]+=1
                a,b=tag[x],tag[y]
                tag=[b if k==a else k for k in tag]
        p=sum(1<<i for i,t in enumerate(d) if t%2)
        u=sum(1<<i for i,t in enumerate(d) if t)
        odd.append(p)
        used.append(u)
        md.append(max(d))
        bivalent.append(sum(1<<i for i,t in enumerate(d) if t==2))
        if S and max(d)<=2 and len({tag[i] for i,t in enumerate(d) if t})==1:
            payments.append(S)
    return full,odd,used,md,bivalent,payments


def compute(n,E,all_graphs):
    full,odd,used,md,bivalent,payments=tables(n,E)
    m=len(E)
    short=[s for s in payments if odd[s] and s.bit_count()<=3]
    normal=[1]+[0]*full
    for s in range(1,full+1):
        for t in short:
            if (s&-s)&t and t&s==t and not(odd[t]&odd[s^t]):
                normal[s]+=normal[s^t]

    @lru_cache(None)
    def check(S):
        mcount=fcount=0
        for M in subsets(S):
            if used[M].bit_count()!=2*M.bit_count():
                continue
            F=S^M
            L=trees(n,[e for i,e in enumerate(E) if F>>i&1])
            if L is None:
                continue
            z=1
            for h in L:
                if len(h)==1 and not used[S]>>h[0]&1:
                    continue
                b=sum(bivalent[S]>>i&1 for i in h)
                if b>=2:
                    break
                if not b:
                    z*=len(h)-1
            else:
                fcount+=z
                mcount+=z%2
        allowed=[s for s in payments if s&S==s and not (odd[s]&~bivalent[S])
                 and s.bit_count()%3 != (1 if odd[s] else 0)]

        def families(left,start):
            count=1
            for j in range(start,len(allowed)):
                p=allowed[j]
                if used[p]&left==used[p]:
                    count+=families(left^used[p],j+1)
            return count

        pack=families(used[S],0)
        assert (pack-fcount)%2==0 and (mcount-normal[S])%2==0
        assert (mcount-pack)%2==0
        stats["short comparison graphs"]+=1
        stats["odd response"]+=pack%2
        return normal[S]

    if all_graphs:
        for S in range(full+1):
            if md[S]<=3:
                check(S)
        return

    assert md[full]==3 and odd[full]==(1<<n)-1
    long=[p for p in payments if odd[p] and p.bit_count() in (6,7,14,15)]
    scopes=[]
    for mask in range(1,1<<n):
        Y=sum(1<<j for j,(x,y) in enumerate(E) if mask>>x&1 and mask>>y&1)
        out=3*mask.bit_count()-2*Y.bit_count()
        if out==3 and bivalent[Y].bit_count()==3 and md[Y]<=3 and \
               odd[Y].bit_count()==mask.bit_count()-3:
            H=sum(1 for s in payments if not odd[s] and used[s]==mask and s&Y==s)
        else:
            H=None
        scopes.append((mask,Y,out,H))

    def shore_checks(S):
        for mask,Y,out,H in scopes:
            labels=list(range(n))
            for j,(x,y) in enumerate(E):
                if (S&Y)>>j&1:
                    a,b=labels[x],labels[y]
                    labels=[b if k==a else k for k in labels]
            c=len({labels[i] for i in range(n) if mask>>i&1})
            assert out+2*(Y&~S).bit_count()>=3*c
            stats["all shore tests"]+=1
            if H is not None and not(Y&~S):
                assert H%2
                assert (bivalent[S]&mask).bit_count()<=1
                stats["three-port equalities"]+=1

    total=surviving=0

    def choose(left,free,start):
        nonlocal total,surviving
        term=check(left)
        total+=term
        if term%2:
            surviving+=1
            shore_checks(left)
        for j in range(start,len(long)):
            p=long[j]
            if p&left==p and odd[p]&free==odd[p]:
                choose(left^p,free^odd[p],j+1)

    choose(full,(1<<n)-1,0)
    T=catalogue(n,E)
    actual=sum(T["red"][s]*T["blue"][full^s] for s in range(full+1))
    assert total==actual
    print("Cubic n, full partitions, odd long families",n,total,surviving)


def main():
    for n in range(1,6):
        compute(n,list(combinations(range(n),2)),True)
    compute(6,[(i,j) for i in range(3) for j in range(3,6)],False)
    compute(8,[(i,i^(1<<j)) for i in range(8) for j in range(3)
               if i<(i^(1<<j))],False)
    compute(10,[(0,1),(0,4),(0,7),(1,2),(1,6),(2,5),(2,8),(3,4),
                (3,6),(3,7),(4,9),(5,8),(5,9),(6,9),(7,8)],False)
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
