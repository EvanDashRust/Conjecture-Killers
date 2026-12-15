"""A width-three bag path with no offshoots in a four-vertex-connected host."""
from functools import cache
from itertools import product
from collections import defaultdict
import separator3_language as g
from strip3_hole import OLD
def ops(D):
    B=sum(1<<i for i in (4,8,16) if i<=D)
    answer=[]
    for mask in range(8):
        E=tuple((v,3) for v in range(3) if mask>>v&1)
        a=tuple(sum(v in e for e in E) for v in range(4))
        ins,ext=g.templates((OLD,),E)
        ban=[0]*6
        mat=[[0]*7 for _ in range(6)]
        for l,t in ins:
            assert len(t)==1
            ban[t[0][1]]|=B>>l
        for p,l,t in ext:
            mat[p][t[0][1] if t else 6]|=1<<l
        answer.append((a,ban,mat))
    return answer
def run(D,depth):
    g.D=D;g.plus.cache_clear()
    matrices=ops(D)
    curr={((4,4,4),(0,)*6)}
    def dom(a,b):
        return any(g.dominates(p,b) for p in g.orient(a))
    for i in range(depth):
        nxt=set()
        for s in curr:
            for d,m in g.orient(s):
                for a,ban,mat in matrices:
                    if a[3]+d[2]<4 or any(b&c for b,c in zip(m,ban)):continue
                    deg=(a[0],min(4,d[0]+a[1]),min(4,d[1]+a[2]))
                    mm=[]
                    for row in mat:
                        val=row[6]
                        for b,c in zip(m,row):val|=g.plus(b,c)
                        mm.append(val)
                    out=g.norm((deg,tuple(mm)))
                    if any(dom(q,out) for q in nxt):continue
                    nxt.difference_update([q for q in nxt if dom(out,q)])
                    nxt.add(out)
        print("bound",D,"layers",i+1,"lower profiles",len(nxt),flush=True)
        if not nxt or curr==nxt:break
        curr=nxt
    return nxt
if __name__=="__main__":
    run(8,40)
