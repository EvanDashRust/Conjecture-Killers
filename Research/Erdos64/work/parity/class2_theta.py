"""Find central-commutator-relator cycles that are simple for every odd order."""
from pathlib import Path
from itertools import permutations
import json

def find(lengths,target,limit=30):
    # State in the free group of nilpotence class two, in integral Heisenberg
    # coordinates; (i,j,k)*(a,b,c)=(i+a,j+b,k+c+i*b).
    states=[(0,0,0)]
    steps=[]
    seen=[{(0,0):{0}},{}]
    def rec(side,x,y,z,w):
        if len(steps)>=limit:return
        for a,(dx,dy) in enumerate(((0,0),(1,0),(0,1))):
            if steps and steps[-1]==a:continue
            if side:dx,dy=-dx,-dy
            i,j,h=x+dx,y+dy,z+x*dy
            d=w+lengths[a];k=1-side
            if d>target:continue
            if k==0 and (i,j,h)==(0,0,0):
                if d==target and a!=steps[0]:return steps+[a]
                continue
            if d==target:continue
            dic=seen[k]
            # Missing origins of words of fixed length can be rejected by the
            # minimal charge to return all three arm-exponent balances to zero.
            # Net index sum of the outgoing arms is 0 at left and 1 at right.
            lower=abs(i)*lengths[1]+abs(j)*lengths[2]+abs(k-i-j)*lengths[0]
            if d+lower>target:continue
            # Distinct sheets in every odd class-two group with [x,y]!=1.
            # If a coordinate difference has abs 1 or 2, it cannot be a
            # multiple of the odd commutator order >=3.
            if any((abs(i-u) not in (1,2) and abs(j-v) not in (1,2)) for u,v in dic if (u,v)!=(i,j)):continue
            old=dic.get((i,j),set())
            if any((q:=abs(h-t))==0 or q&(q-1) for t in old):continue
            dic[i,j]=old|{h};steps.append(a)
            sol=rec(k,i,j,h,d)
            steps.pop()
            if old:dic[i,j]=old
            else:del dic[i,j]
            if sol is not None:return sol
    return rec(0,0,0,0,0)
if __name__=='__main__':
    import sys
    l=tuple(map(int,sys.argv[1:4]))
    for t in map(int,sys.argv[4:]):
        z=find(l,t)
        print(l,t,z,flush=True)
