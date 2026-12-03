"""Monotone exact finite-cutoff relaxation for rooted cactus networks."""
from functools import lru_cache
from itertools import combinations_with_replacement
from cactus_leaf import labels


@lru_cache(None)
def members(m):
    return tuple(i for i in range(m.bit_length()) if m>>i&1)


def closure(cap,ks=(3,5),steps=200,report=True):
    limit=(1<<(cap+1))-1
    O={sum(1<<x for x in s) for s in labels(cap)[0]}
    @lru_cache(None)
    def compat(a,b,d):
        return not any(0<=v-x-2*d<=cap and b>>(v-x-2*d)&1 for v in [1<<j for j in range(1,cap.bit_length())] for x in members(a))
    def ring(k,options,full=False):
        def rec(word):
            pos=len(word)
            if pos==k-(not full):
                yield tuple(word);return
            for p in options:
                if all(compat(p,q,pos-i) and compat(p,q,k-pos+i) for i,q in enumerate(word)):
                    yield from rec([*word,p])
        return rec([])
    def shrink(sets):
        S=[]
        for s in sorted(sets,key=lambda x:(x.bit_count(),x)):
            if not any(t&s==t for t in S):S.append(s)
        return set(S)
    N=set();history={}
    for j in range(steps):
        old=set(N); combos=shrink(O|N)
        prior=O|N; new=set()
        for u in N:
            for v in prior:
                if compat(u,v,0):
                    w=((u|v)<<2)&limit;new.add(w)
                    history.setdefault(w,('fork',u,v))
        for k in ks:
            for word in ring(k,combos):
                s=0
                for i,m in enumerate(word,1):s|=(m<<(2+2*i)) | (m<<(2+2*(k-i)))
                s&=limit;new.add(s);history.setdefault(s,('ring',k,word))
        N=shrink(N|new)
        if report:print('iter',j,'new',len(new),'kept',len(N),'smallest',min(m.bit_count() for m in N),'largest min',max(min(members(m),default=cap+1) for m in N),flush=True)
        if old==N:break
        if 0 in N:break
    else:
        raise RuntimeError('Rooted-mask closure did not stabilize')
    T=shrink(N|O)
    for u in N:
        for a,b in combinations_with_replacement(T,2):
            if compat(u,a,0) and compat(u,b,0) and compat(a,b,0):
                print('triple available',members(u),members(a),members(b));return N,history,(u,a,b)
    for k in ks:
        w=next(ring(k,T,True),None)
        if w:print('closed ring',k,[members(m) for m in w]);return N,history,w
    print('no model');return N,history,None


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('cap',type=int);ap.add_argument('ks',nargs='+',type=int);ap.add_argument('--certificate')
    a=ap.parse_args();N,_,witness=closure(a.cap,a.ks)
    if a.certificate:
        import json
        from pathlib import Path
        assert witness is None
        Path(a.certificate).write_text(json.dumps(dict(cap=a.cap,cycles=a.ks,antichain=sorted(N)),indent=1))
