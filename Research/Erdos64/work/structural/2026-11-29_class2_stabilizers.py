"""Proof search for arbitrary orbit stabilizers in the free class-two group with central commutator order p."""
from functools import lru_cache
from heapq import heappop,heappush
from itertools import combinations,product
from pathlib import Path
import json,sys

O=(0,0,0)
class Gamma:
    def __init__(self,p):self.p=p
    def mul(self,g,h):
        x,y,z=g;a,b,c=h;return x+a,y+b,(z+c-y*a)%self.p
    def pow(self,g,q):
        x,y,z=g;return q*x,q*y,(q*z-(q*(q-1)//2)*x*y)%self.p
    def dif(self,g,h):return self.mul(g,self.pow(h,-1))
    def basis(self,gens):
        p=self.p
        if any((x*b-y*a)%p for (x,y,z),(a,b,c) in combinations(gens,2)):return None
        R=list(gens);r=0
        for i in range(2):
            h=next((k for k in range(r,len(R)) if R[k][i]),None)
            if h is None:continue
            R[h],R[r]=R[r],R[h]
            for k in range(r+1,len(R)):
                while R[k][i]:
                    q=R[r][i]//R[k][i]
                    R[r]=self.mul(self.pow(R[k],-q),R[r]);R[k],R[r]=R[r],R[k]
            if R[r][i]<0:R[r]=self.pow(R[r],-1)
            if r==1:
                q=R[0][i]//R[r][i];R[0]=self.mul(self.pow(R[r],-q),R[0])
            r+=1
        if any(t!=O for t in R[r:]):return None
        return tuple(R[:r])
    @lru_cache(None)
    def canon(self,B):
        if B is None:return None
        return min(tuple((x,y,(z+x*v-y*u)%self.p) for x,y,z in B)
                   for u,v in product(range(self.p),repeat=2))
    def red(self,B,g):
        for b in B:
            i=0 if b[0] else 1;q=g[i]//b[i]
            g=self.mul(self.pow(b,-q),g)
        return g

def physical_diffs(G,start,word):
    g=start;P=[[],[]]
    for i,a in enumerate(word):
        P[i%2].append(g);s=1-2*(i%2)
        g=G.mul(g,(s*(a==1),s*(a==2),0))
    assert len(word)%2==0 and all(word[i]!=word[i-1] for i in range(len(word)))
    return G.dif(g,start),{G.dif(x,y) for Q in P for x,y in combinations(Q,2)}

def seek(G,L,B,starts=(O,),hard=False):
    @lru_cache(None)
    def move(v,a):
        side,g=v;s=1-2*side
        return (1-side,G.red(B,G.mul(g,(s*(a==1),s*(a==2),0))))
    for start in starts:
        root=(0,G.red(B,start))
        shortest={root:0};todo=[(0,root)]
        while todo:
            d,v=heappop(todo)
            if shortest[v]!=d:continue
            for a,t in enumerate(L):
                nd=d+t
                if nd>64:continue
                u=move(v,a)
                if nd<shortest.get(u,10**9):
                    shortest[u]=nd;heappush(todo,(nd,u))
        for target in (4,8,16,32,64,128):
            W=[];used={root};steps=0
            def dfs(v,weight):
                nonlocal steps
                steps+=1
                if steps>(200000 if hard else 12000):return None
                for a,t in enumerate(L):
                    if W and W[-1]==a:continue
                    u=move(v,a);nd=weight+t
                    if u==root:
                        if nd==target and W and W[0]!=a:return W+[a]
                        continue
                    if u in used or nd+shortest.get(u,65)>target or nd>=target:continue
                    W.append(a);used.add(u);out=dfs(u,nd)
                    if out:return out
                    used.remove(u);W.pop()
                return None
            out=dfs(root,0)
            if out:return start,out
    return None

def audit(L,p,limit=5000):
    G=Gamma(p);done={};unfinished=[]
    src=Path(__file__).resolve().parent.parent/'parity'
    words=[e['word'] for name in ('A7','H15') for e in json.loads((src/('class2_'+name+'_theta.json')).read_text())['certificates'] if tuple(len(a)-1 for a in e['arms'])==L]
    def go(B):
        if B in done:return
        if len(done)>=limit:raise RuntimeError('limit')
        # The regular word often survives with no possible child at all.
        result=None
        for st in [O,*[(i,j,0) for i,j in product(range(p),repeat=2) if i or j]]:
            w=words[0]
            end,D=physical_diffs(G,st,w)
            if G.red(B,end)==O and all(G.red(B,d)!=O for d in D):
                result=(st,w);break
        if not result:result=seek(G,L,B)
        if not result:
            starts=[(i,j,0) for i,j in product(range(p),repeat=2)]
            result=seek(G,L,B,starts,True)
        if not result:
            done[B]=None;unfinished.append(B);return
        st,w=result;end,D=physical_diffs(G,st,w)
        assert G.red(B,end)==O and all(G.red(B,d)!=O for d in D)
        children={G.canon(G.basis((*B,d))) for d in D}-{None}
        assert B not in children
        done[B]=[st,w]
        for C in sorted(children):go(C)
    go(())
    data=[(B,v) for B,v in done.items()]
    dst=Path(__file__).with_name('2026-11-29_stab_'+('_'.join(map(str,(*L,p))))+'.json')
    dst.write_text(json.dumps(data))
    print(L,p,'states',len(done),'unresolved',len(unfinished),unfinished[:4],flush=True)
    return not unfinished

if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        for L in [(1,2,4),(1,2,5),(1,2,10),(2,3,10)]:audit(L,p)
