"""Optional projected-cycle verification. Run with assertions on."""
assert __debug__
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
def connector_checks():
    # Test ordinary connector graphs J on at most three vertices with
    # up to three stars. All such J pass the connector-only hypothesis.
    counts=Counter()
    for m in (1,2,3):
        E=list(combinations(range(m),2))
        stars=[(u,v,w) for u in range(m) for v in range(m) for w in range(v,m)]
        for bits in range(1<<len(E)):
            J=[e for i,e in enumerate(E) if bits>>i&1]
            for k in (1,2,3):
                for choices in combinations_with_replacement(stars,k):
                    R=[[] for _ in range(m+k)]
                    degrees=[0]*m
                    for a,b in J:
                        R[a].append((b,'J'))
                        R[b].append((a,'J'))
                        degrees[a]+=1;degrees[b]+=1
                    for i,terminals in enumerate(choices,m):
                        for j,y in enumerate(terminals):
                            degrees[y]+=2
                            R[i].append((y,j))
                            R[y].append((i,j))
                    if min(degrees)<2 or degrees.count(2)>1:continue
                    def succeeds(root,x,used,prev,s,n,d):
                        for y,t in R[x]:
                            edge=(min(x,y),max(x,y),t)
                            if edge==prev:continue
                            e=s+(t==0)
                            c=n+(y>=m)
                            b=d+(t=='J')
                            if y==root:
                                if e or c>=3 or b!=2*c:return True
                            elif not (1<<y)&used:
                                if succeeds(root,y,used|1<<y,edge,e,c,b):return True
                        return False
                    assert any(succeeds(i,i,1<<i,None,0,0,0) for i in range(m,m+k))
                    counts[k]+=1
    print('small connector controls by number of copies',sorted(counts.items()))
connector_checks()
