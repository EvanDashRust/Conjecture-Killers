"""Check dyadic perimeter exclusions on one face and a subset of its petals."""
from itertools import product
import argparse


def profiles(m, types):
    allowed=set()
    for w in product(types,repeat=m):
        if m==5 and 5 in w or any(w[i]==w[i-1]==5 for i in range(m)):
            continue
        if any(w>w[i:]+w[:i] for i in range(1,m)):
            continue
        ok=True
        # p is attainable boundary addition, stored as a bit in a bitset.
        # Hold the selection of the first site, accounting for the wrap edge at the end.
        for first in (0,1):
            skip, take = (0,1<<(w[0]-2)) if first else (1,0)
            for f in w[1:]:
                skip,take = skip|take, (skip<<(f-2))|(take<<(f-4))
            sizes=((skip|(take>>(2*first)))<<m)
            if any(sizes>>n&1 for n in (4,8,16,32,64)):
                ok=False
                break
        if ok:
            allowed.add(tuple(w.count(x) for x in types))
    return sorted(allowed)


if __name__=='__main__':
    import z3
    parser=argparse.ArgumentParser()
    parser.add_argument('--extra',type=int,nargs='*',default=[])
    parser.add_argument('--edge',action='store_true')
    parser.add_argument('--grade9',action='store_true')
    args=parser.parse_args()
    small=tuple([5,6,7]+args.extra)
    dummy=100
    types=small+(dummy,)
    coeff={k:z3.Real("a"+str(k)) for k in small}
    coeff[dummy]=0
    edge={(i,j):z3.Real(f'e{i}_{j}') for i in types for j in types if i<j}
    def receive(m,k):
        if not args.edge:
            return coeff[k]-coeff[m]
        if m==k:
            return 0
        return edge[k,m] if k<m else -edge[m,k]
    eps=z3.Real('eps')
    opt=z3.Optimize()
    opt.add(*(coeff[k]>=0 for k in small))
    centers=small+((9,) if args.grade9 and 9 not in small else ())
    for m in centers:
        ps=profiles(m,types)
        print('degree',m,'profiles',len(ps),flush=True)
        for row in ps:
            opt.add(6-m+sum(c*receive(m if m in small else dummy,k) for k,c in zip(types,row))<=-m*eps)
    least=next(k for k in range(9,100) if k not in centers and k not in (16,32,64))
    # At most one in each consecutive pair can be a pentagon.
    for a in types:
        for b in types:
            if not a==b==5:
                opt.add(z3.RealVal(6)/least-1+(receive(dummy,a)+receive(dummy,b))/2 <= -eps)
    opt.maximize(eps)
    print(opt.check(),opt.model(),flush=True)
