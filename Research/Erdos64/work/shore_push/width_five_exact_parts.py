"""Verify the nine small partial graphs are closed up to genuine isomorphism."""
from collections import Counter
from itertools import combinations
from width_five_physical_banks import representatives, glues, adj_and_forbidden

def isomorphic(g,h):
    if g[0]!=h[0] or len(g[2])!=len(h[2]): return False
    n=g[0]
    adj=[adj_and_forbidden(k[0],k[1]) for k in (g,h)]
    ports=[Counter(k[2]) for k in (g,h)]
    options={u:[v for v in range(n) if len(adj[0][u])==len(adj[1][v]) and ports[0][u]==ports[1][v]] for u in range(n)}
    order=sorted(range(n),key=lambda u:len(options[u]))
    mapped={}
    def extend(i):
        if i==n: return True
        u=order[i]
        for v in options[u]:
            if v in mapped.values(): continue
            if any((x in adj[0][u])!=(y in adj[1][v]) for x,y in mapped.items()): continue
            mapped[u]=v
            if extend(i+1): return True
            del mapped[u]
        return False
    return extend(0)

def main():
    reps=representatives()
    rules=Counter()
    total=0
    for i,a in enumerate(reps):
        for j in range(i,len(reps)):
            b=reps[j]
            for q in range(min(len(a[2]),len(b[2]))+1):
                if len(a[2])+len(b[2])-2*q>5: continue
                for g in glues(a,b,q):
                    total+=1
                    if adj_and_forbidden(g[0],g[1]) is None: continue
                    fits=[k for k,h in enumerate(reps) if isomorphic(g,h)]
                    assert len(fits)==1,(g,fits)
                    rules[i,j,fits[0]]+=1
    print('physical glues',total,'surviving labelled-endpoint attachments',sum(rules.values()))
    print('exact unlabelled grammar',sorted(rules.items()))
    print('maximum number of actual vertices in a clean planted part',max(g[0] for g in reps))

if __name__=='__main__':
    main()

