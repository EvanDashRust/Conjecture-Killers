"""One real deficient site sent through a width-three decomposition, with a second defect at closure."""
from itertools import permutations,combinations,product
from functools import cache
from collections import defaultdict
from argparse import ArgumentParser
import separator3_language as g
import separator3_physical as f
import json

D=16
def bad():return sum(1<<q for q in (4,8,16,32,64) if q<=D)
def op(slots,states,edges,variable):
    deg=[sum(v in e for e in edges) for v in range(4)]
    for j,(P,S) in enumerate(zip(slots,states)):
        if j!=variable:
            for u,k in zip(P,S[0]):deg[u]+=k
    def fx(l,t):
        val=1<<l; key=6
        for j,k in t:
            if j==variable:key=k
            else:val=g.plus(val,states[j][1][k])
        return key,val
    ban=[0]*6; mat=[[0]*7 for _ in range(6)]
    inside,out=g.templates(slots,edges)
    for l,t in inside:
        key,mask=fx(l,t)
        if not mask:continue
        if key==6:
            if mask&bad():return
        else:
            for d in (4,8,16,32):
                if d<=D:
                    for a in range(d+1):
                        if mask>>(d-a)&1:ban[key]|=1<<a
    for k,l,t in out:
        key,mask=fx(l,t)
        mat[k][key]|=mask
    return tuple(deg),tuple(ban),tuple(tuple(r) for r in mat)
def families():
    regular=f.read_states()
    opts=sorted({s for t in regular for s in g.orient(t)})
    root=(0,1,2); slots=((1,2,3),(0,2,3),(0,1,3))
    # Parallel variables are permuted freely before application.
    mats={}
    for s in opts:
        o=op((root,root),(None,s),(),0)
        if o:mats[(True,)+o]=(None,s)
    for n in range(3):
        P=slots[:n+1]
        for mask in range(8):
            E=tuple((i,3) for i in range(3) if mask>>i&1)
            allowed=[[s for s in opts if not any(f.bad_edge(s,Q,*e) for e in E)] for Q in P[1:]]
            for ss in product(*allowed):
                if n==2 and f.pair_fails(ss[0],P[1],ss[1],P[2]):continue
                o=op(P,(None,)+ss,E,0)
                if o:mats[(False,)+o]=(ss,E)
    # Introduce the unique degree-two defect. Its neighbors must total exactly two.
    # The small catalogue's degree coordinates are exact on these representatives;
    # to use only their upper guarantees allow >=2, hence include the ordinary seed.
    seeds=set(regular); seed_proofs={s:None for s in regular}
    for n in range(4):
        P=slots[:n]
        for mask in range(8):
            E=tuple((i,3) for i in range(3) if mask>>i&1)
            opts2=[[s for s in opts if not any(f.bad_edge(s,Q,*e) for e in E)] for Q in P]
            for ss in product(*opts2):
                if any(f.pair_fails(ss[i],P[i],ss[j],P[j]) for i,j in combinations(range(n),2)):continue
                o=op(P,ss,E,-1)
                if o is None:continue
                deg,_,mat=o
                if deg[3]<2:continue
                sig=g.norm((tuple(min(3,k) for k in deg[:3]),tuple(r[6] for r in mat)))
                seeds.add(sig);seed_proofs.setdefault(sig,(P,ss,E))
    return opts,seeds,mats,seed_proofs
def apply(m,d,s):
    same,a,ban,M=m
    if not same and a[3]+d[2]<3:return
    if any(x&y for x,y in zip(ban,s)):return
    ds=d if same else (0,d[0],d[1])
    deg=tuple(min(3,x+y) for x,y in zip(ds,a))
    out=[]
    for r in M:
        y=r[6]
        for x,b in zip(s,r):y|=g.plus(x,b)
        out.append(y)
    return g.norm((deg,tuple(out)))
def dom(s,t):
    return any(g.dominates(p,t) for p in g.orient(s))
def keep(P,s):
    if any(dom(t,s) for t in P):return
    P.difference_update([t for t in P if dom(s,t)])
    P.add(s)
def close(s):
    # With one defect in a patch, allow a second degree-two site at root port 0.
    for d,m in g.orient(s):
        for mask in range(8):
            E=tuple(e for i,e in enumerate(combinations(range(3),2)) if mask>>i&1)
            if any(x+sum(i in e for e in E)<(2 if i==0 else 3) for i,x in enumerate(d)):continue
            ins,_=g.templates(((0,1,2),),E)
            if not any((m[t[0][1]]<<k if t else 1<<k)&bad() for k,t in ins):return d,m,E
def run(rounds):
    g.D=D;g.plus.cache_clear()
    opts,seeds,mats,seed_proofs=families()
    history={}
    print("transfer templates",len(mats),"seeds",len(seeds),flush=True)
    P=set()
    for s in seeds:keep(P,s)
    old=set()
    for i in range(rounds):
        print("round",i,"effective types",len(P),flush=True)
        for s in P:
            hit=close(s)
            if hit:
                print("feasible abstract root",s,hit,flush=True)
                from partial3_defect_witness import save
                save(s,hit,seed_proofs,history,D)
                return P,False
        new=set(P)
        for s in P-old:
            for d,v in g.orient(s):
                for m in mats:
                    z=apply(m,d,v)
                    if z:
                        keep(new,z)
                        if z in new and z not in seeds:history.setdefault(z,(s,(d,v),m[0],mats[m]))
        if new==P:
            print("closed; no degree-feasible clean root",flush=True)
            return P,True
        old,P=P,new
    return P,False
if __name__=="__main__":
    p=ArgumentParser();p.add_argument("--rounds",type=int,default=12);p.add_argument("--bound",type=int,default=16);args=p.parse_args();D=args.bound
    run(args.rounds)
