"""Interior puncture and optional identification at a three-link shore interface."""
from itertools import permutations
from collections import Counter
from joint_ring_barrier import make_equal_order_left, make_right


def cut_signature(g, root):
    other = 1-root
    a,b = sorted(g[root])
    assert len(g[root]) == 2 and other not in (a,b)
    tips=(a,b,other)
    signature=[]
    for mask in range(3):
        ends=[tips[j] for j in range(3) if j!=mask]
        start,end=ends
        buckets=[set(),set()]
        def visit(v,used):
            if v==end:
                buckets[int(tips[mask] in used)].add(len(used)-1)
                return
            for w in g[v]:
                if w!=root and w not in used:
                    visit(w,used|{w})
        visit(start,{start})
        signature.append(buckets)
    return tips,signature


def first_power(a,b,h):
    return min((x+y+h for x in a for y in b if x+y+h>=4 and
                (x+y+h)&(x+y+h-1)==0),default=0)


def readout(A,B,perm,h):
    """h[i]=0 for a fused port pair, else 1 for a unit joining edge."""
    for i,j in enumerate(perm):
        t=sum(h)-h[i]
        for p in (0,1):
            for q in (0,1):
                if p and q and not h[i]:
                    continue
                witness=first_power(A[i][p],B[j][q],t)
                if witness:return witness
    return 0


def degrees_ok(g,root,ports,k,otherroot,otherports,perm):
    for i,u in enumerate(ports):
        v=otherports[perm[i]]
        duplicates=sum(ports[j] in g[u] and otherports[perm[j]] in k[v] for j in range(3))
        if len(g[u])-(root in g[u])+len(k[v])-(otherroot in k[v])-duplicates <3:
            return False
    return True


def check(g,k,root,otherroot):
    ports,A=cut_signature(g,root)
    otherports,B=cut_signature(k,otherroot)
    counts=Counter()
    for perm in permutations(range(3)):
        for u in range(8):
            h=tuple((u>>j)&1 for j in range(3))
            if u==0 and not degrees_ok(g,root,ports,k,otherroot,otherports,perm):
                counts['all fused, local degree too low']+=1
            counts[(3-sum(h),bool(readout(A,B,perm,h)))]+=1
    return counts


if __name__=='__main__':
    g=make_equal_order_left().adj
    k=make_right()[0].adj
    for r,s in ((0,0),(0,1),(1,0),(1,1)):
        print('punctures',r,s,dict(check(g,k,r,s)),flush=True)
