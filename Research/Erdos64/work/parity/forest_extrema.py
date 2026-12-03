from itertools import combinations,permutations
from collections import Counter
from pathlib import Path
import json
def no4(n,E):
    N=[set()for i in range(n)]
    for a,b in E:N[a].add(b);N[b].add(a)
    return all(len(N[a]&N[b])<=1 for a,b in combinations(range(n),2))
def types(n,s):
    E=list(combinations(range(n),2));seen=set();out=[]
    for S in combinations(E,s):
        if S in seen or not no4(n,S):continue
        out.append(S)
        for p in permutations(range(n)):seen.add(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in S)))
    return out
if __name__=='__main__':
 t=types(6,7)
 print('6,7 types',len(t),t,'size8',len(types(6,8)))
