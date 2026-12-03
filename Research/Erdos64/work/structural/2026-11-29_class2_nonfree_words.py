"""Words simple from at least one point of any odd class-two orbit for a given mod-p stabilizer line."""
from itertools import combinations,product
from pathlib import Path
import json

def mult(a,b):
    x,y,z=a;i,j,k=b
    return x+i,y+j,z+k-y*i

def inv(a):
    x,y,z=a;return -x,-y,-z-x*y

def find(L,p,line,K=24):
    A=[[(0,0,0)],[]]
    def dfs(W,h,G,B):
        for a in range(3):
            if W and W[-1]==a:continue
            s=1 if len(W)%2==0 else -1
            z=mult(G,(s*(a==1),s*(a==2),0));x,y,c=z
            side=(len(W)+1)%2;H=h+L[a]
            if side==0 and x==y==0 and c%p==0:
                if W[0]!=a and H>=4 and H&(H-1)==0:return W+[a]
                continue
            rem=K-len(W)-1
            if abs(x)+abs(y)+abs(side-x-y)>rem:continue
            if not any(H<2**j<=H+rem*max(L) for j in (3,4,5,6,7,8)):continue
            bad=set(B)
            for t in A[side]:
                v=mult(z,inv(t));i,j,k=v
                if i%p==j%p==0:
                    if i or j or k%p==0:break
                elif (i*line[1]-j*line[0])%p==0:
                    # the coordinate pair is nonzero mod p, so a collision can
                    # hold at at most 1/p of the points.
                    u=inv(v)
                    bad.add(min((i,j,k%p),(u[0],u[1],u[2]%p)))
            else:
                if len(bad)>=p:continue
                A[side].append(z);ret=dfs(W+[a],H,z,bad);A[side].pop()
                if ret:return ret
        return None
    return dfs([],0,(0,0,0),set())

if __name__=='__main__':
    import sys
    p=int(sys.argv[1]);K=int(sys.argv[2]);out=[]
    for L in [(1,2,4),(1,2,5),(1,2,10),(2,3,10)]:
        for line in [(0,1),*((1,j) for j in range(p))]:
            w=find(L,p,line,K)
            out.append((L,p,line,w))
            print(L,p,line,sum(L[a] for a in w) if w else None,flush=True)
    Path(__file__).with_name(f'2026-11-29_class2_nonfree_p{p}.json').write_text(json.dumps(out))
