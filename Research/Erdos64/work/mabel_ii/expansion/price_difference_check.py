"""Independent finite tests for the forest difference and rank iteration."""
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction as F
from random import Random
import networkx as nx


rng = Random(202701021531)
counts = Counter()


def changes(trees, order):
    # Distances between actual leaf positions can exceed one.
    lo,hi=order[0], order[-1]
    if lo==hi:
        return 0,{0}
    G=nx.path_graph(range(lo,hi+1))
    for leaves,T in trees:
        labels=sorted(leaves & set(order))
        for x in labels[1:]:
            nx.add_path(G,nx.shortest_path(T,labels[0],x))
    bins=defaultdict(set)
    for p in nx.all_simple_paths(G,lo,hi):
        t=sum(isinstance(a,int) and not isinstance(b,int) for a,b in zip(p,p[1:]))
        bins[(t+1)//2].add(len(p)-1-(hi-lo))
        counts["physical paths"]+=1
    assert bins[0]=={0}
    menu={0}
    first=None
    for s in range(1,2*len(order)+3+2*hi**2):
        menu.update(bins.get(s,()))
        diffs={x-y for x in menu for y in menu}
        if s==1:
            first=diffs
        if len(diffs)<s+1:
            assert len(first)<=s
            return s-1, first
    raise AssertionError("budget")


def random_forest():
    n=rng.randint(4,10)
    order=sorted(rng.sample(range(30),n))
    groups=defaultdict(set)
    k=rng.randint(1,4)
    for x in order:
        groups[rng.randrange(k)].add(x)
    trees=[]
    for key,leaves in sorted(groups.items()):
        T=nx.Graph()
        m=rng.randint(1,7)
        for i in range(1,m):
            T.add_edge((key,i),(key,rng.randrange(i)))
        for x in sorted(leaves):
            T.add_edge(x,(key,rng.randrange(m)))
        trees.append((leaves,T))
    r,D=changes(trees,order)
    cut=order[n//2-1]
    select=[(L,T) for L,T in trees if min(L)<=cut<max(L)]
    left=sorted(x for L,_ in select for x in L if x<=cut)
    for L,T in select:
        a,b=min(L),max(v for v in L if v<=cut)
        A=nx.shortest_path_length(T,a,b)-(b-a)
        vals=set()
        for U,H in select:
            if L==U:
                continue
            y=max(U)
            for x in sorted(v for v in U if a<v<b):
                # One price against a reversed two-turn path.
                B=nx.shortest_path_length(H,x,y)-(y-x)
                delta=A+2*(b-x)
                alt=nx.shortest_path_length(T,a,b)+(b-x)+nx.shortest_path_length(H,x,y)-(y-a)
                assert alt-B==delta and delta in D
                vals.add(delta)
                counts["straddling reversals"]+=1
        assert len(vals)==sum(x not in L and a<x<b for x in left)
        assert len(vals)<=r+1
    if left:
        M=max(left.index(max(x for x in L if x<=cut))-left.index(min(L))+1
              for L,_ in select)
        total=0
        for shift in range(2*M):
            kept=defaultdict(list)
            for L,_ in select:
                sub=sorted(v for v in L if v<=cut)
                bins={(left.index(v)+shift)//(2*M) for v in sub}
                if len(bins)==1:
                    kept[next(iter(bins))].extend(sub)
            paid=0
            for group in kept.values():
                total+=len(group)
                rr,_=changes(select,sorted(group))
                paid+=rr
            assert paid<=r
            counts["rank allocations"]+=1
        assert total>=M*len(left)
        counts["surviving shifted lists"]+=1


def packets_and_rates():
    for _ in range(1000):
        acc={0}
        k=10**5
        for j in range(1,6):
            A=set(rng.sample(range(-10,11),rng.randint(2,8)))
            diffs={x-y for x in A for y in A}
            k=min(k,len(diffs))
            new={x+y for x in acc for y in A}
            assert len(new)**2>=len(diffs)*len(acc)
            assert len(new)**(2**j)>=k**(2**j-1)
            acc=new
            counts["actual sum packets"]+=1
    for j in range(5,160):
        a=F(1,3)+F(1,3*j)
        # The limiting threshold (1-al)/(2-al) must be strictly below a.
        al=F(1,2)-F(1,2*j)
        assert (1-al)/(2-al)<a
        th=(F(1,2)+al)/2
        b=(1+th/(1-th))/2
        q=F(2)
        for depth in range(200):
            if a*q>1:
                break
            q=1+q/(2-al)
        assert q<3 and a*q>1
        nu=1-th-th/b
        assert nu>0
        h=2+int((q+th-1)/nu)
        assert (h-1)*nu+1-th>q
        assert al>0 and al<th and b<1
        counts["finite rank iterations"]+=depth
        counts["rational guard targets"]+=1
    for j in range(1,5):
        A={sum(x*10**i for i,x in enumerate(ds)) for ds in product((0,1,3),repeat=j)}
        assert len({x+y for x in A for y in A})==6**j
        assert len({x-y for x in A for y in A})==7**j
        counts["decimal obstructions"]+=1


if __name__=="__main__":
    for _ in range(600):
        random_forest()
    packets_and_rates()
    for key,x in sorted(counts.items()):
        print(key,x)
    print("PASS. No claim of a finite ceiling.")
