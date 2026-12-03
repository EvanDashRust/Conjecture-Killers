"""Extend a rooted mask invariant; prune a partial output as soon as it dominates a mask."""
import argparse,json
from functools import lru_cache
from pathlib import Path
from cactus_leaf import labels
from cactus_closure import members


def extend(cert,hi,out):
    data=json.loads(Path(cert).read_text());cap=data['cap'];N=set(data['antichain']);M=(1<<(cap+1))-1
    ks=[k for k in range(3,hi+1) if k&(k-1)];O={sum(1<<x for x in s) for s in labels(cap)[0]}
    def shrink(L):
        T=[]
        for q in sorted(L,key=lambda x:(x.bit_count(),x)):
            if not any(q&t==t for t in T):T.append(q)
        return set(T)
    @lru_cache(None)
    def forbidden(u,d):
        return sum(1<<y for y in {2**j-2*d-x for x in members(u) for j in range(1,cap.bit_length())} if 0<y<=cap)
    def passes(u,v,d):return not v&forbidden(u,d)
    for step in range(200):
        old=N.copy();stats=0
        for u in old:
            for v in old|O:
                if passes(u,v,0):N.add(((u|v)<<2)&M)
        N=shrink(N);P=sorted(shrink(old|O));full=(1<<len(P))-1
        @lru_cache(None)
        def good(k,d):
            return [sum(1<<j for j,v in enumerate(P) if not v&(forbidden(u,d)|forbidden(u,k-d))) for u in P]
        def visit(k,complete):
            nonlocal stats
            indices=list(range(0 if complete else 1,k))
            val={i:[(p<<(2+2*i)|p<<(2+2*(k-i)))&M for p in P] for i in indices}
            def dfs(D,s):
                nonlocal stats,N
                stats+=1
                if not complete and any(s&t==t for t in N):return
                if not D:
                    if complete:raise ValueError(('full ring',k))
                    N={t for t in N if t&s!=s}|{s};return
                i=min(D,key=lambda v:(D[v].bit_count(),min(v,k-v)));z=D[i]
                while z:
                    bit=z&-z;z-=bit;q=bit.bit_length()-1
                    E={h:x&good(k,abs(h-i))[q] for h,x in D.items() if h!=i}
                    if all(E.values()):dfs(E,s|val[i][q])
            dfs({i:full for i in indices},0)
        for k in ks:visit(k,False)
        print('pass',step,'antichain',len(N),'partial assignments',stats,flush=True)
        if old==N:
            for k in ks:visit(k,True)
            print('closed full rings excluded',stats,flush=True)
            Path(out).write_text(json.dumps(dict(cap=cap,cycles=ks,antichain=sorted(N)),indent=1));return
    raise RuntimeError('gave up on stabilization')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cert');p.add_argument('hi',type=int);p.add_argument('out');a=p.parse_args();extend(a.cert,a.hi,a.out)
