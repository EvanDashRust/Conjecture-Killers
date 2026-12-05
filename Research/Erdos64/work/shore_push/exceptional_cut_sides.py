"""Enumerate clean physical sides at the one exceptional 6..10 carving cut."""

from collections import Counter
import sys

from width_five_exact_parts import isomorphic
from width_five_physical_banks import representatives, glues, adj_and_forbidden


def has_16(graph):
    if len(graph)<16:
        return False
    def step(u,start,mask,left):
        if not left:
            return start in graph[u]
        return any(step(w,start,mask|(1<<w),left-1) for w in graph[u]
                   if w>start and not (mask & (1<<w)))
    return any(step(u,u,1<<u,15) for u in range(len(graph)))


def main(path, allow_sixteen=False):
    reps=representatives()
    bank={d:[(1,(),(0,)*d)] for d in range(6,11)}
    before=Counter()
    for j,a in enumerate(reps):
        for b in reps[j:]:
            for q in range(min(len(a[2]),len(b[2]))+1):
                d=len(a[2])+len(b[2])-2*q
                if not 6<=d<=10:
                    continue
                for h in glues(a,b,q):
                    nb=adj_and_forbidden(h[0],h[1]);
                    if nb is None:
                        continue
                    before[d]+=1
                    if not allow_sixteen and has_16(nb):
                        continue
                    if not any(isomorphic(h,k) for k in bank[d]):
                        bank[d].append(h)
    print('labelled open glues before C16',dict(sorted(before.items())))
    for d,reps in bank.items():
        print('cut',d,'isomorphism types',len(reps),'orders',dict(sorted(Counter(k[0] for k in reps).items())))
    with open(path,'w',encoding='ascii') as output:
        for d,reps in bank.items():
            for n,edges,ports in reps:
                fields=[d,n,len(edges),*ports,*[v for e in edges for v in e]]
                print(*fields,file=output)


if __name__=='__main__':
    main(sys.argv[1], '--allow-sixteen' in sys.argv[2:])
