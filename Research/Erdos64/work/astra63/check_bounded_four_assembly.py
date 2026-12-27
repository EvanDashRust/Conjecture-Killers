"""Supporting finite controls for bounded_four_assembly.md.
The graph computations here are examples, independent of the proof checks
in check_four_shore_margin.py and check_paired_shore.py.
"""
from fractions import Fraction
from itertools import combinations,product
from math import gcd
from random import Random


def paths(g,x,y):
    def visit(v,used):
        if v==y:
            yield used
            return
        for z in g[v]-used:
            yield from visit(z,used|{z})
    return list(visit(x,{x}))


def powers(g):
    def walk(x,v,used):
        if len(used) in (4,8,16) and x in g[v]:yield len(used)
        if len(used)>=16:return
        for y in g[v]-used:
            if y>x:yield from walk(x,y,used|{y})
    return {n for x in g for n in walk(x,x,{x})}


def read(masks):
    # Explicit four-port fragments extracted from the earlier small
    # examples p4_20.txt. Bit zero (the temporary apex) is ignored.
    h={i+1:{j+1 for j in range(len(masks)) if m>>(j+1)&1}
       for i,m in enumerate(masks)}
    assert all(x not in a and all(x in h[y] for y in a) for x,a in h.items())
    return h


def example():
    A=read((133,26,276,44,81,161,322,137))
    B=read((69,26,21,44,81,35))
    # Explicit hypotheses of the paired-passage theorem.
    for h in (A,B):
        assert not powers(h)
        U={x for x in h if len(h[x])==3}
        assert all(len(h[x])==2 for x in h.keys()-U) and len(h)-len(U)==4
        for r in range(1,len(U)+1):
            for S in combinations(U,r):
                assert sum(len(h[x]-set(S)) for x in S)>=3
        for x in h:
            todo=[min(h.keys()-{x})]
            for z in todo:
                todo.extend(h[z]-{x}-set(todo))
            assert len(todo)==len(h)-1

    P=(5,6)
    L,R=(1,5),(3,6)
    Q=(1,6)
    left={len(z)-1 for z in paths(A,*P)}
    right={len(z)-1 for z in paths(B,*Q)}
    through={len(p)+len(q)-2 for x,y in (R,R[::-1])
             for p in paths(B,L[0],x) for q in paths(B,L[1],y) if not p&q}
    assert left=={1,5,6} and right=={1,4,5} and through=={3,4}
    assert 16 in {a+b+c+4 for a,b,c in product(left,through,right)}
    for x,y in product((L,L[::-1]),(Q,Q[::-1])):
        g={(i,v):{(i,w) for w in h[v]} for i,h in enumerate((A,B,B)) for v in h}
        for j,(out,ins) in enumerate(((P,x),(R,y))):
            for v,w in zip(out,ins):
                assert len(g[j,v])==len(g[j+1,w])==2
                g[j,v].add((j+1,w));g[j+1,w].add((j,v))
        assert powers(g)=={16}
        for start in (0,1):
            f={v:{w for w in a if start<=w[0]<=start+1}
               for v,a in g.items() if start<=v[0]<=start+1}
            assert not powers(f)
    print('three physical pieces of orders 8,6,6, four seam choices')
    print('dyadic lengths on one or two pieces none, on three pieces 16')


def attainable(menus):
    reach=1
    for M in menus:
        new=0
        for x in M:new|=reach<<x
        reach=new
    return reach


def check_sums():
    random=Random(6381)
    systems=0
    for P in (4,5,6,8):
        choices=[tuple(x for x in range(P+1) if mask>>x&1)
                 for mask in range(3,1<<(P+1),2)]
        choices=[u for u in choices if gcd(*u) in (1,2)]
        C=8*P*P
        for j in range(8):
            n=2*C+P+j
            menus=[random.choice(choices) for _ in range(n)]
            reach=attainable(menus)
            assert all(reach>>x&1 for x in range(C,n-C+1,2))
            systems+=1
        D=1<<(8*P*C-1).bit_length()
        assert 8*P*C<=D<16*P*C
        for j in range(4):
            # Abstract menus satisfy t_i+2=c_i and c_i+max(increment)<=P.
            # Use slightly larger P for nontrivial choices.
            scale=P+4
            loss=8*scale**2
            target=1<<(8*scale*loss-1).bit_length()
            c=[];a=[];b=[];incr=[];prefix=[]
            while not prefix or prefix[-1]<2*target+2*scale:
                M=random.choice(choices)
                x=random.randrange(4,scale+1-max(M))
                c.append(x);incr.append(M)
                u=random.randrange(2,scale+1)
                v=random.choice([w for w in range(2,scale+1) if (w+u-x)%2==0 and w+u>=x+2])
                a.append(u);b.append(v)
                prefix.append(x+(prefix[-1] if prefix else 0))
            inds=[0]
            for _ in range(2):
                i=inds[-1]
                inds.append(next(k for k in range(i+1,len(c))
                                 if prefix[k]-prefix[i]>=target-2*loss))
            u,v=next((u,v) for u,v in combinations(range(3),2)
                     if (prefix[inds[u]]-a[inds[u]]-prefix[inds[v]]+a[inds[v]])%2==0)
            x,y=inds[u],inds[v]
            gap=(v-u)*target-a[x]-b[y]-sum(c[x+1:y])
            assert gap%2==0 and loss<=gap<=y-x-1-loss
            assert attainable(incr[x+1:y])>>gap&1
    assert 2*(Fraction(4,175)+Fraction(1,308))<=Fraction(1,19)
    print('increment systems',systems,'three endpoint trials',16)


if __name__=='__main__':
    assert __debug__
    example()
    check_sums()
    print('PASS. Examples and arithmetic controls only.')
