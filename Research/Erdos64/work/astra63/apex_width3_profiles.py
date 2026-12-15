"""Lower path signatures for a single real apex over a width-three graph.

The three red coordinates only use first hits, and the test deliberately
restricts each witness to one segment in each child.
"""
from itertools import combinations,permutations,product
from functools import cache
from collections import defaultdict
import separator3_language as g

D=32
BAD=sum(1<<d for d in (4,8,16,32))
def orient(s):
    d,m=s
    return tuple(set((tuple(d[p] for p in perm),tuple(m[2*p+j] for p in perm for j in (0,1))+tuple(m[6+p] for p in perm)) for perm in permutations(range(3))))
orient=cache(orient)
@cache
def templates(slots,E):
    steps=[[] for _ in range(5)]
    for j,S in enumerate(slots):
        for k,w in enumerate(S):
            u,v=[i for i in S if i!=w]
            for a,b in ((u,v),(v,u)):
                for flag in (0,1):steps[a].append((b,(1<<w) if flag else 0,j,2*k+flag))
            steps[4].append((w,0,j,6+k));steps[w].append((4,0,j,6+k))
    for j,(u,v) in enumerate(E,start=len(slots)):
        steps[u].append((v,0,j,-1));steps[v].append((u,0,j,-1))
    inside=set();out=set()
    def go(s,x,used,parts,choose,cost):
        for y,foot,idx,k in steps[x]:
            if parts>>idx&1 or used&foot:continue
            ch=choose+((idx,k),) if k>=0 else choose
            cc=cost+(k<0)
            if y==s:
                if parts:inside.add((cc,tuple(sorted(ch))))
                continue
            if used>>y&1:continue
            now=used|foot|(1<<y)
            if s<y<3 and not (now&16):
                w=3-s-y
                out.add((2*w+int(bool(now&(1<<w))),cc,tuple(sorted(ch))))
            if s==4 and y<3 and now&7==1<<y:
                out.add((6+y,cc,tuple(sorted(ch))))
            go(s,y,now,parts|(1<<idx),ch,cc)
    for s in range(5):go(s,s,1<<s,0,(),0)
    return sorted(inside,key=lambda q:len(q[1])),sorted(out)
def val(ss,l,t):
    x=1<<l
    for j,k in t:
        x=g.plus(x,ss[j][1][k])
        if not x:break
    return x
@cache
def survival(slots,ss,E):
    a,_=templates(slots,E)
    return not any(val(ss,l,t)&BAD for l,t in a)
def make(slots,ss,E,forget):
    deg=[sum(u in e for e in E) for u in range(4)]
    for s,p in zip(ss,slots):
        for u,d in zip(p,s[0]):deg[u]+=d
    if forget and deg[3]<3:return
    # H is 2-connected; at least two physical outer sites are contacted in H.
    if sum(bool(i) for i in deg[:3])<2:return
    if not survival(slots,ss,E):return
    _,out=templates(slots,E)
    masks=[0]*9
    for k,l,t in out:masks[k]|=val(ss,l,t)
    return min(orient((tuple(min(3,d) for d in deg[:3]),tuple(masks))))
def root_possible(s):
    B=(0,1,2);pairs=list(combinations((0,1,2),2))+[(i,4) for i in B]
    for mask in range(64):
        E=tuple(p for i,p in enumerate(pairs) if mask>>i&1)
        # Degree in H is at least two even when the apex is used.
        if any(s[0][u]+sum(u in e for e in E)<3 for u in B):continue
        if survival((B,),(s,),E):return E
def run(depth,cap):
    g.D=D;g.plus.cache_clear()
    slots=((1,2,3),(0,2,3),(0,1,3))
    pool=set()
    for r in range(1,depth+1):
        kept=set(pool);oriented=sorted({t for s in pool for t in orient(s)})
        def add(s):
            if s is None or s in kept:return
            if any(g.dominates(t,s) for a in kept for t in orient(a)):return
            kept.difference_update([a for a in kept if any(g.dominates(t,a) for t in orient(s))])
            kept.add(s)
        for i,p in enumerate(oriented):
            for q in oriented[:i+1]:add(make(((0,1,2),)*2,(p,q),(),False))
        tested=0
        for n in range(4):
            P=slots[:n]
            for mask in range(16):
                E=tuple((i,3) for i in (0,1,2,4) if mask>>(i if i<3 else 3)&1)
                opts=[[s for s in oriented if survival((p,),(s,),E)] for p in P]
                def step(j,ss):
                    nonlocal tested
                    if j==n:
                        tested+=1
                        if tested>cap:raise RuntimeError(("limit",r,len(kept)))
                        add(make(P,ss,E,True))
                    else:
                        for s in opts[j]:
                            if all(survival((P[k],P[j]),(z,s),()) for k,z in enumerate(ss)):
                                step(j+1,ss+(s,))
                step(0,())
        print("depth",r,"oriented",len(oriented),"tested",tested,"effective",len(kept),flush=True)
        for s in kept:
            if root_possible(s) is not None:
                print("relaxed root survives",s,root_possible(s));return False
        if kept==pool:
            print("closure with all roots forced");return True
        pool=kept
if __name__=="__main__":
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 5,100000)
