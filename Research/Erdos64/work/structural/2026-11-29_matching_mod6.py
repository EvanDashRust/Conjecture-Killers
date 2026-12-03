"""Can matching edge lengths 2/3 on an otherwise unit cubic kernel support only 6-divisible even cycles?"""
from pathlib import Path
from itertools import combinations
import sys

def decode(line):
    n=ord(line[0])-63;b=[(ord(c)-63>>k)&1 for c in line[1:] for k in (5,4,3,2,1,0)]
    return n,[(i,j) for x,(i,j) in zip(b,((i,j) for j in range(n) for i in range(j))) if x]

def cycles(n,ed):
    a=[[] for i in range(n)]
    for j,(u,v) in enumerate(ed):a[u].append((v,j));a[v].append((u,j))
    out=[]
    for s in range(n):
        def walk(v,vis,es,first):
            for w,k in a[v]:
                if w==s and v>first:out.append(tuple(es+[k]))
                elif w>s and not vis&(1<<w):walk(w,vis|(1<<w),es+[k],first)
        for w,k in a[s]:
            if w>s:walk(w,(1<<w)|(1<<s),[k],w)
    return sorted(out,key=len)

def test(n,ed):
    cs=cycles(n,ed);m=len(ed)
    # Mod-6 reachability of a partly assigned cycle, used for propagation.
    inc=[[] for _ in range(m)]
    for j,c in enumerate(cs):
        for x in c:inc[x].append(j)
    blocked=tuple(sum(1<<i for i,e in enumerate(ed) if i!=j and set(e)&set(f)) for j,f in enumerate(ed))
    w=[0]*m; totals=[len(x) for x in cs];left=[len(x) for x in cs]
    def search(mask):
        if not mask:
            return [v or 1 for v in w] if all(v%6 not in (2,4) for v in totals) else None
        # Short violated cycles when all unset weights are default identify a necessary next repair.
        bad=next((c for j,c in enumerate(cs) if totals[j]%6 in (2,4)),None)
        if bad is None:return [v or 1 for v in w]
        choices=[i for i in bad if mask>>i&1]
        for i in choices:
            mask^=1<<i
            for k in (2,3):
                w[i]=k
                for j in inc[i]:totals[j]+=k-1
                new=mask&~blocked[i]
                if all(totals[j]%6 not in (2,4) or any(new>>x&1 for x in c) for j,c in enumerate(cs)):
                    result=search(new)
                    if result:return result
                for j in inc[i]:totals[j]-=k-1
            w[i]=0
        return None
    result=search((1<<m)-1)
    if result:
        assert all(sum(result[i] for i in c)%6 not in (2,4) for c in cs)
        marks=[e for e,w in zip(ed,result) if w>1]
        assert len(set(x for e in marks for x in e))==2*len(marks)
    return result

if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        loc=Path(__file__).resolve().parents[1]/'reviewer'/f'cub{n:02}.g6'
        for j,s in enumerate(loc.read_text().splitlines()):
            v,es=decode(s);res=test(v,es)
            if res is not None:print('witness',n,s,es,res,flush=True);exit()
        print(n,j+1,'none',flush=True)
