"""Exact finite-cap tests on three independently infinite rays with one unlabelled junction."""
from collections import Counter
from itertools import product
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'parity'))
from orbit_bicyclic import profile

def system(cap):
    full_specs={}
    for i in range(4*cap):
        spec=frozenset(x for x in profile(i) if x<=cap)
        eligible=i==1 or i>=2 and i%2==0
        if spec in full_specs:assert full_specs[spec][1]==eligible
        else:full_specs[spec]=i,eligible
    specs=sorted((a for a in full_specs if not any(b<a and full_specs[b][1]==full_specs[a][1] for b in full_specs)),key=lambda a:full_specs[a])
    indices=[full_specs[a][0] for a in specs];flags=[full_specs[a][1] for a in specs]
    n=len(indices);w=cap//2-1;full=(1<<n)-1
    allowed=[]
    for d in range(1,w+1):
        allowed.append([sum(1<<j for j,b in enumerate(specs) if all((s:=x+y+2*d)>cap or s&(s-1) for x in a for y in b)) for a in specs])
    states=[(full,)*w];ids={states[0]:0};rows=[]
    for s in states:
        row={}
        for i in range(n):
            if not (s[0]>>i)&1:continue
            t=tuple(a&table[i] for a,table in zip(s[1:]+(full,),allowed))
            if not all(t):continue
            if t not in ids:ids[t]=len(states);states.append(t)
            row[i]=ids[t]
        rows.append(row)
    live=set(range(len(states)))
    while True:
        z={s for s in live if any(t in live for t in rows[s].values())}
        if z==live:break
        live=z
    rows=[{i:t for i,t in row.items() if t in live} for row in rows]
    return indices,flags,allowed,rows

def junction(cap,goal=2):
    labels,eligible,ok,rows=system(cap);w=len(ok);n=len(labels);full=(1<<n)-1
    # Start the three rays at automaton state zero. The remaining local
    # domains receive constraints from earlier positions on other rays.
    @lru_cache(None)
    def solve(depth,arm,states,domains,flags):
        if depth>=w:
            return {flags:((),1)}
        if arm==3:return solve(depth+1,0,states,domains,flags)
        ds=list(domains);key=arm*(w-1)+depth-1;allowed=ds[key]
        ans={}
        for j,t in rows[states[arm]].items():
            if not allowed>>j&1:continue
            changed=ds.copy()
            # Entries for previously read symbols are immaterial; erase
            # to merge automaton states with equivalent continuations.
            changed[key]=0
            valid=True
            for b in range(3):
                if b==arm:continue
                for d2 in range(depth+(b<arm),w-depth+1):
                    k=b*(w-1)+d2-1
                    changed[k]&=ok[depth+d2-1][j]
                    if not changed[k]:valid=False;break
                if not valid:break
            if not valid:continue
            state=list(states);state[arm]=t
            newflags=flags|(int(eligible[j])<<arm) if depth==goal else flags
            for mask,(word,cnt) in solve(depth,arm+1,tuple(state),tuple(changed),newflags).items():
                old=ans.get(mask,((),0))
                ans[mask]=((labels[j],)+word,old[1]+cnt)
        return ans
    res=solve(1,0,(0,0,0),(full,)*(3*(w-1)),0)
    print('cap',cap,'goal',goal,'raw states',len(rows),'cache',solve.cache_info(),flush=True)
    for mask,(word,count) in sorted(res.items()):print(bin(mask)[2:].zfill(3),count,tuple(word[i::3] for i in range(3)),flush=True)

if __name__=='__main__':junction(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 2)
