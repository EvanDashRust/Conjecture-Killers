"""Exercise circuit changes, interval bills, and asymmetric scales."""
from collections import Counter
from fractions import Fraction as F
from random import Random

rng=Random(640914)
C=Counter()


def legs(seq):
    return {tuple(sorted((seq[j-1],v))) for j,v in enumerate(seq)}


def turns(seq):
    return {v:tuple(sorted((seq[j-1],seq[(j+1)%len(seq)])))
            for j,v in enumerate(seq)}


def split(edges):
    # Split an even edge set into simple cycles without copying any edge.
    pool=set(edges)
    answer=[]
    while pool:
        row=[min(pool)[0]]
        while True:
            x=row[-1]
            e=min(e for e in pool if x in e and (len(row)<2 or row[-2] not in e))
            y=sum(e)-x
            if y in row:
                seq=row[row.index(y):]
                assert len(seq)>=3 and legs(seq)<=pool
                pool-=legs(seq)
                answer.append(seq)
                break
            row.append(y)
    assert sum(len(x) for x in answer)==len(edges)
    return answer


def edits():
    for n in range(4,37):
        old=list(range(n))
        for _ in range(130):
            new=rng.sample(range(n+4),rng.randint(3,n-1))
            if rng.randrange(2)==0:
                new.sort()
            if rng.randrange(2)==0:
                new.reverse()
            oldedges=legs(old)
            newedges=legs(new)
            drop=oldedges-newedges
            add=newedges-oldedges
            v=len(add)
            touched=set().union(*add)
            assert len(touched)<=2*v
            loops=split(drop|add)
            assert len(loops)<=v+1
            extra=[row for row in loops if not legs(row)&add]
            if extra:
                assert len(extra)==1 and legs(extra[0])==oldedges and not oldedges&newedges
                C['entire old circuit exception']+=1
            tt=[turns(row) for row in loops]
            B=turns(old)
            B2=turns(new)
            cost={}
            for table in [B,B2]+tt:
                for x,y in table.items():
                    cost[x,y]=rng.randrange(100001)
            def price(tab):
                return len(tab)+sum(cost[x,y] for x,y in tab.items())
            for x,y in B.items():
                if B2.get(x)!=y and x not in touched:
                    assert sum(t.get(x)==y for t in tt)==1
                    C['lost turns inherited unchanged']+=1
            assert all(B.get(x)==y or x in touched for x,y in B2.items())
            assert abs(price(B)-price(B2))<=len(drop)+sum(map(price,tt))+4*v*100000
            C['circuit difference tests']+=1
            C['multiple simple pieces']+=int(len(tt)>1)
            C['largest number of pieces']=max(C['largest number of pieces'],len(tt))


def physical():
    # Disjoint clique cells. The tests concern only physical simplicity.
    for n in range(3,25):
        for _ in range(60):
            opening=[]
            cost=0
            choices=0
            for i in range(n):
                size=rng.randint(3,12)
                row=[(i,j) for j in range(size)]
                if i%3==1 and rng.randrange(2)==0:
                    opening.append(([row[0]],))
                    continue
                q=rng.randint(0,size-3)
                left=row[:q+1]+row[-1:]
                right=row[:q+2]+row[-1:]
                opening.append((left,right))
                cost+=q+1
                choices+=1
            assert choices*2>=n
            for j in range(choices+1):
                sel=set(rng.sample([i for i,r in enumerate(opening) if len(r)>1],j))
                path=sum((r[int(i in sel)] for i,r in enumerate(opening)),[])
                assert len(path)==len(set(path))==len(legs(path))==n+cost+j
                assert all(opening[i][0][-1]==opening[i][int(i in sel)][-1] and
                           opening[i][0][0]==opening[i][int(i in sel)][0] for i in range(n))
                C['private simultaneous cycle prices']+=1


def margins():
    for x in range(1,100):
        eps=F(x,100)
        d=eps/20
        theta=eps/3
        for u in range(1,31):
            t=F(u,31)*d/10
            b=d+t
            small=eps-4*d
            assert b<small
            assert t+2*d+small<eps-d
            assert 4*d+t+b<eps-d
            assert 4*d+2*t<5*d
            assert 5*d+t<eps and t<d and 2*t<theta<eps-t
            C['two-stage trimming and edit exponents']+=1
    for _ in range(3000):
        length=rng.randint(2000,200000)
        base=rng.randint(length,10**7)
        baseline2=base+rng.randint(-length//30,length//30)
        size2=length-rng.randint(1,length//10)
        a,b=base+rng.randint(0,length//30),base+length//10
        c,d=baseline2+rng.randint(0,size2//30),baseline2+size2//10
        assert max(a,c)<=min(b,d)
        C['overlap with either sign of price change']+=1


if __name__=='__main__':
    edits()
    physical()
    margins()
    for k in sorted(C):
        print(k,C[k])
