"""Find identical three-ray cap-safe junctions, with optional distance-two ineligibility."""
from functools import lru_cache
from orbit_junction import system,profile
import sys
def run(cap,goal):
    indices,flags,ok,rows=system(cap);w=len(ok);full=(1<<len(indices))-1
    @lru_cache(None)
    def solve(depth,state,ds):
        if depth>=w:return ()
        for i,t in rows[state].items():
            if depth==2 and flags[i]!=goal:continue
            if not ds[0]>>i&1:continue
            if 2*depth<=w and not ok[2*depth-1][i]>>i&1:continue
            nu=list(ds[1:]);usable=True
            for d in range(depth+1,w-depth+1):
                nu[d-depth-1]&=ok[d+depth-1][i]
                if not nu[d-depth-1]:usable=False;break
            if usable:
                sol=solve(depth+1,t,tuple(nu))
                if sol is not None:return (i,)+sol
        return None
    ans=solve(1,0,(full,)*(w-1))
    print(cap,goal,solve.cache_info(),'YES' if ans is not None else 'NO',flush=True)
    if ans is None:return
    state=0
    for i in ans:state=rows[state][i]
    seq=list(ans);seen={}
    while state not in seen:
        seen[state]=len(seq);i,t=next(iter(rows[state].items()));seq.append(i);state=t
    split=seen[state]
    print('prefix',[indices[i] for i in seq[:split]],'period',[indices[i] for i in seq[split:]],flush=True)

if __name__=='__main__':run(int(sys.argv[1]),bool(int(sys.argv[2])))
