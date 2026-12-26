"""Branch on low Posa endpoints of a rooted spanning path (vertices 0,...,n-1)."""
import argparse
from itertools import combinations
from collections import Counter

def closes(adj,x,y):
    # Prospective chord. The partial graph was dyadic-free.
    last=(1<<(len(adj).bit_length()-1))-1
    def dfs(v,seen,r):
        if adj[v]>>y&1 and r>0 and (r+2)&(r+1)==0: return True
        if r+1>=last: return False
        a=adj[v]&~seen
        while a:
            b=a&-a; a^=b
            if dfs(b.bit_length()-1,seen|b,r+1): return True
        return False
    return dfs(x,1<<y|1<<x,0)

def orbit(adj,stop=True):
    start=tuple(range(len(adj)))
    seen={start}
    queue=[start]
    for p in queue:
        x=p[-1]
        if stop and adj[x].bit_count()<3: return x,None
        for j in range(len(adj)-2):
            if adj[x]>>p[j]&1:
                q=p[:j+1]+p[:j:-1]
                if q not in seen:
                    seen.add(q)
                    queue.append(q)
    return -1,seen

def rootpaths(adj,stop=True):
    n=len(adj)
    seen=set()
    def dfs(p,mask):
        if not mask:
            if stop and adj[p[-1]].bit_count()<3: return p[-1]
            seen.add(p)
            return -1
        a=adj[p[-1]]&mask
        while a:
            b=a&-a; a^=b
            d=dfs(p+(b.bit_length()-1,),mask^b)
            if d>=0: return d
        return -1
    return dfs((0,),(1<<n)-2),seen

def run(n,mode,degree_cap,budget=0):
    adj=[0]*n
    def toggle(x,y):
        adj[x]^=1<<y;adj[y]^=1<<x
    for i in range(n-1): toggle(i,i+1)
    stats=Counter()
    def dfs():
        stats["nodes"]+=1
        if budget and stats["nodes"]>budget: raise TimeoutError
        x,_=orbit(adj)
        if x<0 and mode=='all': x,_=rootpaths(adj)
        if x<0 and mode=="noend" and any(adj[0]>>p[-1]&1 for p in orbit(adj,False)[1]): return
        if x<0:
            print("hit",n,[(i,j) for i in range(n) for j in range(i+2,n) if adj[i]>>j&1])
            for fun in (orbit,rootpaths):
                _,s=fun(adj,False)
                print(fun.__name__,len(s),sorted(Counter(p[-1] for p in s).items()))
            return True
        want=3-adj[x].bit_count()
        choices=[y for y in range(n-1,-1,-1) if x!=y and not(adj[x]>>y&1)
                 and adj[y].bit_count()<degree_cap and not closes(adj,x,y)]
        if len(choices)<want: stats["dead"]+=1;return
        for ys in combinations(choices,want):
            toggle(x,ys[0])
            if want==2 and closes(adj,x,ys[1]):
                toggle(x,ys[0]);continue
            if want==2: toggle(x,ys[1])
            if dfs(): return True
            for y in ys: toggle(x,y)
    try:
        status="hit" if dfs() else "none"
    except TimeoutError: status="incomplete"
    print(n,mode,degree_cap,status,dict(stats),flush=True)
    return status
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("end",type=int)
    p.add_argument("--cap",type=int,default=3)
    p.add_argument("--mode",choices=["all","orbit","noend"],default="orbit")
    p.add_argument("--budget",type=int,default=0)
    a=p.parse_args()
    for n in range(a.start,a.end+1):
        if run(n,a.mode,a.cap,a.budget)=="hit": break
