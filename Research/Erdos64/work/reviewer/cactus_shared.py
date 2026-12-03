"""Two transfer types permit different rings to meet at one vertex."""
import argparse,json
from functools import lru_cache
from pathlib import Path
from cactus_leaf import labels
from cactus_closure import members


def close(cap,hi,out=None,init=None):
    O={sum(1<<x for x in a) for a in labels(cap)[0]};M=(1<<(cap+1))-1
    B=set();R=set();ks=[k for k in range(3,hi+1) if k&(k-1)]
    if init:
        data=json.loads(Path(init).read_text());assert data['cap']==cap
        B=set(data['bridge']);R=set(data['shared'])
    def shrink(L):
        T=[]
        for s in sorted(L,key=lambda x:(x.bit_count(),x)):
            if not any(s&t==t for t in T):T.append(s)
        return set(T)
    @lru_cache(None)
    def forbid(u,d):
        return sum(1<<j for j in {2**i-x-2*d for i in range(1,cap.bit_length()) for x in members(u)} if 0<j<=cap)
    for stage in range(300):
        oldB,oldR=B.copy(),R.copy();total=0
        B|={r<<2&M for r in oldR}
        B|={((b|c)<<2)&M for b in oldB for c in O|oldB if not c&forbid(b,0)}
        B=shrink(B)
        P=sorted(shrink(O|oldB|oldR));L=(1<<len(P))-1
        @lru_cache(None)
        def rel(k,d):
            return [sum(1<<j for j,v in enumerate(P) if not v&(forbid(u,d)|forbid(u,k-d))) for u in P]
        def test(k,full):
            indices=list(range(0 if full else 1,k))
            val={i:[((p<<(2*i))|(p<<(2*(k-i))))&M for p in P] for i in indices}
            def solve(D,s,w):
                nonlocal R,total
                total+=1
                if not full and any(s&t==t for t in R):return
                if not D:
                    if full:raise ValueError(('full-ring countermodel in this finite relaxation',k,w))
                    R={t for t in R if t&s!=s}|{s};return
                i=min(D,key=lambda j:(D[j].bit_count(),min(j,k-j)));z=D[i]
                while z:
                    bit=z&-z;z-=bit;j=bit.bit_length()-1
                    nd={h:t&rel(k,abs(h-i))[j] for h,t in D.items() if h!=i}
                    if all(nd.values()):solve(nd,s|val[i][j],w+[(i,P[j])])
            solve({i:L for i in indices},0,[])
        for k in ks:test(k,False)
        print('pass',stage,'bridge',len(B),'shared',len(R),'nodes',total,flush=True)
        if B==oldB and R==oldR:
            for k in ks:test(k,True)
            print('all full rings excluded',total,flush=True)
            if out:Path(out).write_text(json.dumps(dict(cap=cap,cycles=ks,bridge=sorted(B),shared=sorted(R)),indent=1))
            return
    raise RuntimeError('closure did not stabilize')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cap',type=int);p.add_argument('circ',type=int);p.add_argument('out');p.add_argument('--init');q=p.parse_args()
    close(q.cap,q.circ,q.out,q.init)
