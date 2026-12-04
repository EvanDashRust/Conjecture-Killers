"""Exact two-terminal order-vs-distance test. Enumerate a disjoint-path rim then fill deficiencies."""
from collections import Counter
import argparse

def bits(x):
    while x:
        v=x & -x
        yield v.bit_length()-1
        x^=v

def near_rim(d,extra,left,right,counts):
    n=2*d+extra
    a,b=d+left,d+right
    rim=a+b
    if rim<3 or (rim&(rim-1))==0: return
    t=a
    adj=[0]*n
    def toggle(x,y):
        adj[x]^=1<<y; adj[y]^=1<<x
    for v in range(rim): toggle(v,(v+1)%rim)
    need=[3]*n; need[0]=need[t]=2
    mask=(1<<n)-1
    def distances(x):
        seen=front=1<<x
        ds=[n+1]*n
        i=0
        while front:
            nxt=0
            for v in bits(front):
                ds[v]=i; nxt|=adj[v]
            front=nxt & ~seen;seen|=front;i+=1
        return ds
    def closes(x,y,steps,used):
        if steps==1: return bool(adj[x]&(1<<y))
        return any(closes(v,y,steps-1,used|(1<<v))
                   for v in bits(adj[x]&~used&~(1<<y)))
    def solve(blocked):
        counts['states']+=1
        ds=distances(0); dt=distances(t)
        if ds[t]<d: return
        options=None
        for x in range(n):
            missing=need[x]-adj[x].bit_count()
            if missing<=0: continue
            ys=[]
            for y in bits(mask & ~(adj[x]|blocked[x]|(1<<x))):
                if min(ds[x]+dt[y],ds[y]+dt[x])+1<d: continue
                if closes(x,y,3,1<<x): continue
                ys.append(y)
            if len(ys)<missing: return
            if options is None or len(ys)-missing<options[0]:
                options=(len(ys)-missing,x,ys)
        if options is None: return tuple(adj)
        _,x,ys=options
        old=blocked[:]
        for y in ys:
            # Reject if the new edge closes a previously simple dyadic path.
            if not any(closes(x,y,(1<<k)-1,1<<x) for k in range(3,n.bit_length())):
                toggle(x,y)
                ans=solve(blocked[:])
                toggle(x,y)
                if ans is not None: return ans
            blocked[x]|=1<<y;blocked[y]|=1<<x
        blocked[:]=old
    return solve([0]*n)

def run(e):
    for extra in range(e+1):
        count=Counter(); successes=0
        for d in range(1,4*extra+5):
            for i in range(extra+1):
                for j in range(i,extra-i+1):
                    if d+i==d+j==1: continue
                    count['rims']+=1
                    w=near_rim(d,extra,i,j,count)
                    if w is not None:
                        successes+=1
                        print('first completion',d,extra,i,j,w,flush=True)
                        return
        print('extra',extra,'rim templates',count['rims'],'search states',count['states'],'completions',successes,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('excess',type=int,default=2,nargs='?')
    run(p.parse_args().excess)
