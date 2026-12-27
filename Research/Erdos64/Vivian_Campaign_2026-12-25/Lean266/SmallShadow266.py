"""Exhaustive labelled 2/3-contact families on up to six branches.

Each chosen middle has 2 or 3 branches. C4-freeness means no branch pair
appears twice. Reject exactly when a cyclic list of four distinct branches
has four distinct middle labels along its four sides (physical C8).
A physical cycle of length >=16 needs >=8 distinct branch vertices.
No repository code or samples used.
"""
from itertools import combinations, permutations

def search(n):
    pairs=list(combinations(range(n),2))
    index={p:i for i,p in enumerate(pairs)}
    choices=[(s, [index[p] for p in combinations(s,2)], len(s)-1)
             for k in (2,3) for s in combinations(range(n),k)]
    rings=[]
    for vs in combinations(range(n),4):
        a=vs[0]
        for b,c,d in permutations(vs[1:]):
            if b<d:
                rings.append([index[tuple(sorted(p))] for p in ((a,b),(b,c),(c,d),(d,a))])
    labels=[-1]*len(pairs)
    used=[False]*len(choices)
    nodes=0; valid=0; maxw=-1; maximizers=0; example=[]
    def rec(start,wt,chosen):
        nonlocal nodes,valid,maxw,maximizers,example
        nodes+=1
        valid+=1
        if wt>maxw:
            maxw=wt; maximizers=1; example=chosen[:]
        elif wt==maxw: maximizers+=1
        for j in range(start,len(choices)):
            s,inds,w=choices[j]
            if any(labels[i]>=0 for i in inds): continue
            for i in inds: labels[i]=j
            if not any(all(labels[i]>=0 for i in ring) and len({labels[i] for i in ring})==4 for ring in rings):
                rec(j+1,wt+w,chosen+[s])
            for i in inds: labels[i]=-1
    rec(0,0,[])
    return nodes,valid,maxw,maximizers,example

if __name__=='__main__':
    for n in range(1,7):
        nodes,valid,maxw,count,example=search(n)
        print(f"n={n} nodes={nodes} valid={valid} maximum weighted={maxw} maximizers={count} example={example}")
