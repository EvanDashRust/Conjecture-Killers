"""Suppress endpoints of a chord orbit of the Hamiltonian sextet graph."""
from f6_mark import HERE,read_g6,short_cycles,omitted
from f6_bases import save
from collections import Counter
from itertools import combinations
def main():
    adj=read_g6(HERE/'n620_k3_g15.g6')
    match=lambda u:next(v for v in adj[u] if (v-u)%620 not in (1,619))
    pairs=[(u,match(u)%20) for u in range(20) if u<match(u)%20]
    for num in [1,2]:
        for removed in combinations(pairs,num):
            skip={u for p in removed for u in p}
            remaining=[u for u in range(620) if u%20 not in skip]
            name={v:i for i,v in enumerate(remaining)};n=len(remaining)
            es=[(i,(i+1)%n) for i in range(n)]
            es += [(i,name[match(v)]) for i,v in enumerate(remaining)]
            a=[set() for _ in remaining]
            for u,v in es:a[u].add(v);a[v].add(u)
            a=[sorted(ns) for ns in a];p=20-2*num
            cycles=short_cycles(a,roots=range(p))
            terms={}
            for c in cycles:
                term=tuple(sorted((v%p, next(k for k,u in enumerate([(v-1)%n,(v+1)%n,next(y for y in a[v] if (v-y)%n not in [1,n-1])]) if u not in [c[i-1],c[(i+1)%len(c)]])) for i,v in enumerate(c)))
                terms[term]=len(c)
            freq=Counter(terms.values());girth=min(freq)
            if girth<12:continue
            if (sum(max(Counter(k for t in terms if len(t)==girth for v,k in t if v==j).values(),default=0) for j in range(p))
                <freq[girth]*((64-4*girth)//2+1)):continue
            filename=f'n{n}_ex'+('_'.join(str(x) for x in sorted(skip)))+'.g6';save(filename,n,es)
            print(filename,sorted(freq.items()),flush=True)

if __name__=='__main__':main()
