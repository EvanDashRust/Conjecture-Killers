"""Check nested boundaries, skew jump budgets, and the final windows."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx


def split(cnt):
    # A synthetic parallel tree with two genuine leads at each branch.
    G=nx.Graph()
    root=("root",0),("root",1)
    todo=[(root,())]
    labels={}
    while todo:
        poles,tag=todo.pop()
        labels[tag]=poles
        if len(tag)==9:
            G.add_edge(*poles)
            continue
        for i in (0,1):
            who=tag+(i,)
            child=(who,0),(who,1)
            G.add_edges_from(zip(poles,child))
            todo.append((child,who))
    G.add_edge(*root)
    D=nx.multi_source_dijkstra_path_length(G,root)
    for tag,poles in labels.items():
        assert all(D[v]==len(tag) for v in poles)
        cnt["nested pairs"]+=1
    # No degree or dyadic qualification is used.


def pieces(cnt):
    # Exhaust small mass lists. The small-jump total is at most one quarter
    # of the allowance. Every adversarial placement is tested separately.
    vals=list(product(range(5),range(3)))
    for a in product(vals,repeat=4):
        m=sum(t for t,u in a)
        if m==0 or 4*sum(u for t,u in a)>m:
            continue
        good=[t for t,u in a if u<=t]
        assert 4*sum(good)>=3*m and 16*max(good)>=3*m
        cnt["piece lists"]+=1


def run_tests(cnt,rng):
    for m in (100,251,900,1280):
        for _ in range(140):
            gaps=set()
            R=set()
            B=0
            for i in range(m):
                if rng.randrange(130)==0:
                    extra=rng.randint(1,4)
                    gaps.update(range(B,B+extra+1))
                    B+=extra
                B+=2
                R.add(B)
            p=30*B
            u=rng.randint(1,p-B//10-8)
            target=1<<(u+B-1).bit_length()
            # Force errors on both sides of the optimal mesh target.
            x=max(1,min(p,max(0,target-u-2*B)+rng.randint(-3,3)))
            assert B-4<=target-u-x<=2*B+4
            found=Counter()
            lost=0
            for y in range(u,u+B//10+1):
                lo,hi=target-x-y-8,target-x-y
                possible=[r for r in range((lo+1)//2,hi//2+1) if r in R]
                if not possible:
                    assert lo<10 or hi>2*B-10 or any(r in gaps for r in range(lo//2-2,hi//2+3))
                    lost+=1
                    continue
                r=possible[0]
                assert y<=target-x-2*r<=y+8
                found[r]+=1
            assert max(found.values(),default=0)<=9
            assert lost<=100*(B-2*m+1)
            cnt["retained starts"]+=sum(found.values())
            cnt["discarded starts"]+=lost
            cnt["sampled pieces"]+=1


def interval_control(cnt,rng):
    for _ in range(175):
        # Unit pairs ensure gcd 1. Mix odd and even endpoint distances.
        H=rng.randrange(4,25)
        width=card=0
        values=1
        for j in range(140):
            w=rng.randint(2,H)
            t=rng.randrange(w)
            A={0,t,t+1,w}
            width+=w
            card+=len(A)-1
            nxt=0
            for y in A:
                nxt|=values<<y
            values=nxt
        d=(12*H*width+card-1)//card
        if width>=2*d:
            mask=(1<<(width-2*d+1))-1
            assert (values>>d)&mask==mask
            cnt["uneven sums"]+=1


if __name__=="__main__":
    cnt=Counter()
    split(cnt)
    pieces(cnt)
    rng=Random(640111)
    run_tests(cnt,rng)
    interval_control(cnt,rng)
    print(sorted(cnt.items()))
