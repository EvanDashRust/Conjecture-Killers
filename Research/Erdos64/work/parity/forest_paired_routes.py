from itertools import combinations,permutations,product
from collections import Counter
from forest_extrema import types,no4

def impossible(E):
    adj=[set()for _ in range(6)]
    for a,b in E:adj[a].add(b);adj[b].add(a)
    # No other short paths share interiors with a packed route that does not touch a leaf.
    J=[(a,b)for a,b in combinations(range(6),2)if not adj[a]&adj[b]]
    if len(J)<5 or not no4(6,J):return dict(ruled_by_J=1)
    assert len(J)==5
    report=Counter()
    for i,j in combinations(range(7),2):
        for x,y in product(range(6),repeat=2):
            # Local compatible simple cycles assembled from the length-2 leaf
            # paths and length-4 packed paths. These meet only at high endpoints
            # unless both use the very same forest leaf.
            bad=False
            for a,b in product(E[i],E[j]):
                F=J+[(a,x),(b,y)]
                if a==x or b==y or len({tuple(sorted(p))for p in F})!=7 or not no4(6,F):
                    bad=True;break
                links=[[]for _ in range(6)]
                for z,(u,v)in enumerate(E):
                    for l,r in ((u,v),(v,u)):links[l].append((r,2,1<<z))
                for z,(u,v)in enumerate(F):
                    flag=0 if z<5 else 1<<(i if z==5 else j)
                    for l,r in ((u,v),(v,u)):links[l].append((r,4,flag))
                def walk(s,u,n,seen,used):
                    for v,d,m in links[u]:
                        if used&m:continue
                        if v==s:
                            if len(seen)>=3 and n+d in (4,8,16,32):return True
                        elif v>s and v not in seen and walk(s,v,n+d,seen|{v},used|m):return True
                    return False
                if any(walk(z,z,0,{z},0)for z in range(6)):bad=True;break
            report['excluded' if bad else 'survives']+=1
    return dict(report)
if __name__=='__main__':
    for E in types(6,7):print(impossible(E))
