"""Universal walks for commutator of order two with otherwise unrestricted two class-two generators."""
from collections import Counter
from itertools import combinations

def universal():
    words={};sides=[[(0,0,0)],[]]
    def dfs(word,i,j,k):
        for a in range(3):
            if word and a==word[-1]:continue
            n=len(word)+1
            sign=1 if n%2 else -1
            x=i+sign*(a==1);y=j+sign*(a==2);z=k-sign*j*(a==1)
            W=word+[a]
            if n%2==0 and (x,y,z%2)==(0,0,0):
                if a!=W[0]:
                    key=tuple(W.count(i) for i in range(3));words.setdefault(key,W)
                continue
            if n==16:continue
            if any((x-u)%2==0 and (y-v)%2==0 and
                   ((x,y)!=(u,v) or (z-w)%2==0) for u,v,w in sides[n%2]):continue
            sides[n%2].append((x,y,z));dfs(W,x,y,z);sides[n%2].pop()
    dfs([],0,0,0)
    return words

if __name__=='__main__':
    W=universal()
    print(len(W),sorted(W))
    for L in [(1,2,4),(1,2,5),(1,2,10),(2,3,10)]:
        result=[]
        for v,w in W.items():
            s=sum(x*y for x,y in zip(L,v))
            if s>=4 and not s&(s-1):result.append((s,v,w))
        print(L,result[:2])
