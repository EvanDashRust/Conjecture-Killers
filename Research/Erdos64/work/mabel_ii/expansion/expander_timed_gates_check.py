"""Finite controls for the extra rail visit and gate-duration accounting.

Run python -B expander_timed_gates_check.py.
"""
from itertools import combinations
from random import Random


def edge(a,b):
    return (a,b) if a<b else (b,a)


def trajectories():
    rng=Random(712311)
    L=31
    j=9
    steps=17
    swaps=loops=trajectories=0
    for _ in range(85):
        H=steps*L
        rails=[]
        start={}
        end={}
        for i in range(j):
            rail=[]
            t=0
            while t<H:
                u=len(start)
                rail.append(u)
                start[u]=t
                t=min(H,t+rng.choice([1,1,2,3,5,7,29,39]))
                end[u]=t
            rails.append(rail)
        old={edge(a,b) for rail in rails for a,b in zip(rail,rail[1:])}
        loss=0
        current=[[] for _ in rails]
        # Visit the third rail directly. A private extra off-rail site
        # on such a connector would not change these old-edge counts.
        for left in range(0,H,L):
            right=left+L
            full=[[v for v in rail if left<=start[v] and end[v]<=right]
                  for rail in rails]
            new=[[v for v in rail if left<=start[v]<right] for rail in rails]
            eligible=[i for i in range(j) if len(full[i])>=2]
            rng.shuffle(eligible)
            updates=[None]*j
            while eligible:
                u=eligible.pop()
                if rng.randrange(3)==0 or not eligible:
                    other=[a for i in range(j) if i!=u for a in full[i]]
                    if not other:
                        continue
                    aux=rng.choice(other)
                    x,y=sorted(rng.sample(full[u],2))
                    loss+=new[u].index(y)-new[u].index(x)
                    updates[u]=(u,new[u][:new[u].index(x)+1]+[aux]+new[u][new[u].index(y):])
                    loops+=1
                else:
                    v=eligible.pop()
                    other=[a for i in range(j) if i not in (u,v) for a in full[i]]
                    if not other:
                        continue
                    aux=rng.choice(other)
                    a=new[u].index(rng.choice(full[u]))
                    b=new[v].index(rng.choice(full[v]))
                    updates[u]=(v,new[u][:a+1]+[aux]+new[v][b:])
                    updates[v]=(u,new[v][:b+1]+[aux]+new[u][a:])
                    swaps+=1
            outgoing=[None]*j
            for i in range(j):
                out,group=updates[i] if updates[i] else (i,new[i])
                assert outgoing[out] is None
                outgoing[out]=current[i]+group
            current=outgoing
        kept=[]
        for p in current:
            assert len(set(p))==len(p)
            assert start[p[0]]==0 and end[p[-1]]==H
            kept.extend(edge(a,b) for a,b in zip(p,p[1:]) if edge(a,b) in old)
            trajectories+=1
        assert len(kept)==len(set(kept))==len(old)-loss
    print("individual paths, swaps, loop changes",trajectories,swaps,loops)


def gates():
    positions=0
    for L in (30,57,105):
        for q in range(2,21):
            pts=[k*(L-1)//(q-1) for k in range(q)]
            if q<=L:
                assert min(y-x for x,y in zip(pts,pts[1:]))<=L/(q-1)
        for d in range(1,8):
            for a,b in combinations(range(L+1),2):
                for e in range(d):
                    for u,v in ((e-d,e),(L-e,L+d-e)):
                        if u in (0,L) or v in (0,L):
                            continue
                        if a<=v+3 and b>=u-3:
                            assert a<=d+4 or b>=L-d-4
                            positions+=1
    print("short boundary gates",positions)


if __name__=="__main__":
    trajectories()
    gates()
