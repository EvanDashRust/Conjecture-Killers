"""Classify light open outputs from one exceptional join and three clean pieces."""
from collections import Counter
from itertools import combinations
import sys
from width_five_physical_banks import representatives
from width_five_exact_parts import isomorphic

def read(path):
    for line in open(path,encoding='ascii'):
        d,n,m,*data=map(int,line.split())
        yield n,tuple(zip(data[d::2],data[d+1::2])),tuple(data[:d])

def spectrum(adj,u,v,bound,blocked=0):
    if u==v: return 1
    def walk(h,mask,left):
        if h==v: return 1
        if left==0: return 0
        out=0
        for b in adj[h]:
            if not (mask>>b & 1): out |= walk(b,mask | (1<<b),left-1)<<1
        return out
    return walk(u,(1<<u)|blocked,bound)

def attachments(a,b,q,limit):
    na,ea,pa=a
    nb,eb,pb=b
    g=[set() for _ in range(na+nb)]
    base=ea+tuple((na+u,na+v) for u,v in eb)
    for u,v in base: g[u].add(v); g[v].add(u)
    left=list(sorted(Counter(pa).items()))
    right=Counter(na+v for v in pb)
    forbidden=sum(1<<i for i in (1,2,3,7,15) if i<limit)
    selected=[]
    def fill(i,remaining):
        if remaining==0:
            used=Counter(k for e in selected for k in e)
            ports=tuple(pa)+tuple(na+x for x in pb)
            ports=tuple((Counter(ports)-used).elements())
            yield na+nb,base+tuple(selected),ports
            return
        if i==len(left) or remaining>sum(n for _,n in left[i:]): return
        u,cap=left[i]
        # All attachments of one physical site have distinct opposite sites.
        choices=[v for v in right if right[v] and not (spectrum(g,u,v,limit-1)&forbidden)]
        for n in range(min(cap,remaining,len(choices))+1):
            for bundle in combinations(choices,n):
                if any(spectrum(g,v,w,limit-2,1<<u)&(forbidden>>1) for v,w in combinations(bundle,2)): continue
                for v in bundle:
                    right[v]-=1; selected.append((u,v)); g[u].add(v); g[v].add(u)
                yield from fill(i+1,remaining-n)
                for v in reversed(bundle):
                    right[v]+=1; selected.pop(); g[u].remove(v); g[v].remove(u)
    yield from fill(0,q)

def main(path,max_width,limit):
    low=representatives()
    output={d:[] for d in range(6)}
    raw=Counter()
    for a in read(path):
        d=len(a[2])
        if d>max_width: continue
        for b in low:
            e=len(b[2])
            for q in range(min(d,e)+1):
                out=d+e-2*q
                if out>5: continue
                for g in attachments(a,b,q,limit):
                    raw[out]+=1
                    if not any(isomorphic(g,h) for h in output[out]):
                        output[out].append(g)
    print('attachments',dict(raw))
    for d,gs in output.items():
        print('boundary',d,'types',len(gs),'orders',dict(sorted(Counter(g[0] for g in gs).items())))
    new=[g for gs in output.values() for g in gs if not any(isomorphic(g,h) for h in low)]
    new.sort(key=lambda g:(g[0],len(g[2]),g[1]))
    print('new exact types',len(new),'smallest',new[:1])
    return new

if __name__=='__main__':
    main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

