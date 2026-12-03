"""Independent small exhaustive CSP with arc consistency for truncated branch profiles."""
from collections import deque
from functools import lru_cache
@lru_cache(None)
def profile(i):
    if i<=1:return frozenset([i+1])
    n=i//2
    if i%2:
        return frozenset(range(5,4*n+2,4))|{2*d-2 for d in profile(n+1)}
    return frozenset(range(3,4*n,4))|{2*d for d in profile(n)}

def search(lengths,cap,flags,limit=10000000,trace=None):
    types={}
    for i in range(4*cap):
        A=frozenset(x for x in profile(i) if x<=cap)
        e=i==1 or i>0 and i%2==0
        if A in types:assert types[A][1]==e
        else:types[A]=(i,e)
    sets=sorted((a for a in types if not any(b<a and types[b][1]==types[a][1] for b in types)),key=types.get)
    m=len(sets);full=(1<<m)-1;eligible=sum(1<<i for i,s in enumerate(sets) if types[s][1])
    stations=[(i,j) for i,n in enumerate(lengths) for j in range(1,n+1)]
    rel=[[None]*len(stations) for s in stations];nb=[[] for s in stations];table={}
    for i,(a,b) in enumerate(stations):
        for j,(c,d) in enumerate(stations[:i]):
            dist=abs(b-d) if a==c else b+d
            if 2*dist+2>cap:continue
            if dist not in table:
                power={1<<j for j in range(1,cap.bit_length())}
                table[dist]=[sum((1<<v) for v,B in enumerate(sets) if all(x+y+2*dist not in power for x in A for y in B)) for A in sets]
            rel[i][j]=rel[j][i]=table[dist];nb[i].append(j);nb[j].append(i)
    initial=[full]*len(stations)
    for i,s in enumerate(stations):
        if s in flags:initial[i]&=eligible if flags[s] else full^eligible
    nodes=0;failed=0
    def solve(ds,queue,proof):
        nonlocal nodes,failed
        nodes+=1
        if nodes>limit:raise RuntimeError('budget exceeded')
        while queue:
            i=queue.popleft();old=ds[i]
            if not old:failed+=1;return None
            for j in nb[i]:
                A=ds[j];B=0
                while A:
                    t=A&-A;A-=t
                    if rel[i][j][t.bit_length()-1]&old:B|=t
                if B!=ds[j]:
                    if not B:failed+=1;return None
                    ds[j]=B;queue.append(j)
        if all(d.bit_count()==1 for d in ds):return [types[sets[z.bit_length()-1]][0] for z in ds]
        i=min((i for i,d in enumerate(ds) if d.bit_count()>1),key=lambda i:(ds[i].bit_count(),-len(nb[i])))
        mask=ds[i]
        if proof is not None:proof.extend([i,mask,[]])
        while mask:
            bit=mask&-mask;mask-=bit;new=ds.copy();new[i]=bit
            child=[] if proof is not None else None
            if proof is not None:proof[2].append(child)
            word=solve(new,deque([i]),child)
            if word is not None:return word
        return None
    ans=solve(initial,deque(range(len(stations))),trace)
    return ans,nodes,failed

if __name__=='__main__':
    for n in range(3,9):
        for d in [2,4,6]:
            if d<=n:
                result=search([n]*3,32,{(0,d):False})
                print(n,d,*result,flush=True)
