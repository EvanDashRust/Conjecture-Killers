"""Independent certificate checks for the rooted cactus grammar."""
from collections import Counter,deque
from functools import lru_cache
import json,sys
from pathlib import Path
from cactus_leaf import labels,profile


def analyze(path,check_root=(),check_closure=False):
    data=json.loads(Path(path).read_text()); cap=data['cap']; ks=data['cycles']
    def setbits(z):return frozenset(j for j in range(z.bit_length()) if (z>>j)&1)
    shared='shared' in data
    N=set(map(setbits,data['bridge'] if shared else data['antichain']));R=set(map(setbits,data.get('shared',[])))
    O=set(labels(cap)[0]);powers={1<<i for i in range(1,cap.bit_length())}
    alphabet=sorted((s for s in N|R|O if not any(t<s for t in N|R|O)),key=lambda s:(len(s),sorted(s)))
    genuine=[profile(i) for i in range(2*cap)];resid={A for A in N|R if not any(a<=A for a in genuine)}
    assert len(set(ks))==len(ks)
    @lru_cache(None)
    def ok(u,v,dist):return all(x+y+2*dist not in powers for x in u for y in v)
    def words(k,rooted,forced,check_cover=False):
        n=k-1 if rooted else k
        S=sorted(set(alphabet)|set(forced or []),key=lambda s:(len(s),sorted(s)))
        idx={s:i for i,s in enumerate(S)};allowed=sum(1<<idx[s] for s in alphabet)
        root=allowed if forced is None else sum(1<<idx[s] for s in forced)
        D=[root]+[allowed]*(n-1)
        rel=[None]+[[sum(1<<j for j,v in enumerate(S) if ok(u,v,d) and ok(u,v,k-d)) for u in S] for d in range(1,n)]
        def find(ds,q):
            while q:
                i=q.popleft()
                for j in range(n):
                    if i==j:continue
                    pair_table=rel[abs(i-j)];z=ds[j];survive=0
                    while z:
                        bit=z&-z;z-=bit
                        if pair_table[bit.bit_length()-1]&ds[i]:survive|=bit
                    if not survive:return
                    if survive!=ds[j]:ds[j]=survive;q.append(j)
            if check_cover:
                partial={x+(0 if shared else 2)+2*d for i,bit in enumerate(ds,1) if bit.bit_count()==1 for x in S[bit.bit_length()-1] for d in (i,k-i)}
                if any(t<=partial for t in (R if shared else N)):return
            choice=[i for i,v in enumerate(ds) if v&(v-1)]
            if not choice:
                yield [S[v.bit_length()-1] for v in ds];return
            i=min(choice,key=lambda j:ds[j].bit_count());z=ds[i]
            while z:
                bit=z&-z;z-=bit;out=ds.copy();out[i]=bit
                yield from find(out,deque([i]))
        yield from find(D,deque(range(n)))
    counts=Counter()
    if check_closure:
        for u in R:
            assert any(t<={2+x for x in u} for t in N);counts['shared to bridge']+=1
        for u in N:
            for v in O|N:
                if ok(u,v,0):
                    B={2+x for x in u|v};assert any(t<=B for t in N)
                    counts['binary joins']+=1
        for k in ks:
            assert next(words(k,False,None),None) is None
            for w in words(k,True,None,check_cover=k>=21):
                B={x+(0 if shared else 2)+2*d for i,s in enumerate(w,1) for x in s for d in (i,k-i)}
                assert any(t<=B for t in (R if shared else N)),(k,w)
                counts['ring joins']+=1
    for k in check_root:
        if k&(k-1)==0:continue
        assert next(words(k,False,resid),None) is None,k
        counts['exceptional lengths']+=1
    print(path,'bridge masks',len(N),'shared masks',len(R),'residual masks',len(resid),dict(counts),flush=True)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('certificate');p.add_argument('--check-closure',action='store_true');p.add_argument('--root',nargs=2,type=int)
    a=p.parse_args();analyze(a.certificate,range(a.root[0],a.root[1]+1) if a.root else (),a.check_closure)
