"""Three-vertex-bag corridor inside a cyclically four-edge-connected cubic host, two open ends."""
from functools import cache
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
import separator3_language as g

# One off-corridor singleton attaches to three of the four current bag sites.
OLD=(1,2,3)
T=(4,0,4,0,4,0)
BAD=(1<<3)|(1<<4)|(1<<8)|(1<<16)
@cache
def ops():
    answer=[]
    for omit in (-1,0,1,2,3):
        aux=tuple(v for v in range(4) if v!=omit) if omit>=0 else ()
        for mask in range(8):
            E=tuple((v,3) for v in range(3) if mask>>v&1)
            add=[(v in aux)+sum(v in e for e in E) for v in range(4)]
            slots=(OLD,aux) if aux else (OLD,)
            ins,ext=g.templates(slots,E)
            ban=[0]*6;out=[[0]*7 for _ in range(6)];reject=False
            def ft(t,l):
                k=6
                for idx,j in t:
                    if idx==0:k=j
                    elif j%2==0:l+=2
                    else:return k,None
                return k,l
            for l,t in ins:
                k,j=ft(t,l)
                if j is None:continue
                if k==6:reject|=bool(BAD>>j&1)
                else:ban[k]|=BAD>>j
            if reject:continue
            for i,l,t in ext:
                k,j=ft(t,l)
                if j is not None and j<=16:out[i][k]|=1<<j
            answer.append((tuple(add),tuple(ban),tuple(tuple(r) for r in out),omit,mask))
    return answer
def permute(s):
    return g.orient(s)
def covers(s,t):
    return any(d==t[0] and all(x&y==x for x,y in zip(m,t[1])) for d,m in permute(s))
def advance(s):
    for d,m in permute(s):
        for a,ban,M,omit,mask in ops():
            if a[3]+d[2]!=3 or any(u&v for u,v in zip(m,ban)):continue
            deg=(a[0],d[0]+a[1],d[1]+a[2])
            if max(deg)>3:continue
            masks=[]
            for row in M:
                val=row[6]
                for b,c in zip(m,row):
                    val|=g.plus(b,c)
                masks.append(val)
            yield g.norm((deg,tuple(masks))),(d,m,omit,mask)
def run(depth):
    g.D=16
    current={g.norm((d,(0,)*6)) for d in product(range(4),repeat=3)}
    history=[]
    for k in range(depth):
        out=defaultdict(set)
        for state in current:
            for n,trace in advance(state):
                group=out[n[0]]
                if any(covers(p,n) for p in group):continue
                group.difference_update([p for p in group if covers(n,p)])
                group.add(n)
        nxt=set().union(*out.values()) if out else set()
        print("layers",k+1,"orient-free lower states",len(nxt),flush=True)
        history.append(nxt)
        if not nxt or current==nxt:break
        current=nxt
    return history
if __name__=="__main__":
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 24)
