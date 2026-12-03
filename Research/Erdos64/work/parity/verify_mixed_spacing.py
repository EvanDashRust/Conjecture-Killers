"""Exact verifier for mixed H7A/H15 charges on radius-seven nonbacktracking walks."""
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
from functools import lru_cache
import json
from mixed_spacing_probe import sets
from pole_covers import graph6,LIB
from quotient_network import path_list
R=7
def bad(d,k):
    return d in {1,5,6} or d in {3,7} and k!=1 or d in {2,4} and k>0
def pos(e,f):return 1<<(3*e+min(2,f))
def signature(paths):
    return sum(pos(e,f) for e in range(R+1) for f in range(3) if any(d+e<=R and bad(d+e,k+f) for d,k in paths))
def literal(code):
    return {(i//3+1,i%3)for i in range(3*R)if abs(code)>>i&1}
def convert(code):
    s=signature(literal(code));return ~s if code<0 else s
def verify_local():
    data=sets()
    choices=[(k,v) for k,v in data.items() if k[0]=='A7']
    for d in range(1,R+1):
        for c in range(d):
            r=d-1
            for (_,X),(_,Y) in product(choices,repeat=2):
                if not (bad(d,c) or d==2 and X&set(range(8,12)) and Y&set(range(8,12))):continue
                assert any(8*r+4*c<=p-(x+y+2)<=14*r+14*c for x in X for y in Y for p in (8,16,32,64,128,256))
    # The ordinary H15 permits these same choices. Ground on every component
    # of a partition after deleting inconsistent edges, so all retained paths
    # carry the fixed potential. Membership in this binary partition gives
    # one of two sheet coordinates; an overall sign handles twist direction.
    g=graph6(LIB['H15']);e=(5,6)
    for a,b in combinations(range(3),2):
        z=21842 if (a,b)==(0,1) else 0
        def okay(v,w):
            if tuple(sorted((v,w)))==e:return ((z>>v)^(z>>w))&1
            return not (((z>>v)^(z>>w))&1)
        h=[sum(1<<w for w in range(15)if (row>>w)&1 and okay(v,w)) for v,row in enumerate(g)]
        ls=set(map(len,path_list(h,set(range(15)),a,b)))
        lo,hi=(6,14)if z else (4,8)
        assert set(range(lo,hi+1))<=ls
    print('all 729 endpoint pairs checked at every required distance and turn count; three H15 balanced intervals checked')
def verify():
    verify_local()
    raw=json.loads(Path(__file__).with_name('mixed_message7.json').read_text())
    T={}
    for (a,b),x in raw['dual']:
        s,r=convert(a),convert(b);w=round(40*x)
        if (s,r) in T: assert T[s,r]==w
        T[s,r]=w;T[r,s]=-w
    rep={0:set()};s1=signature({(1,0)});rep[s1]={(1,0)};strong=~s1
    @lru_cache(None)
    def move(s,h):
        v=(~s if s<0 else s)
        return sum(pos(e,f)for e in range(R)for f in range(3)if v&pos(e+1,f+h))
    def rawrep(v):return rep[~v if v<0 else v]
    def ok(a,b,h):
        v=~a if a<0 else a
        return not (a==strong and b==strong) and not any(v&pos(d,k+h) for d,k in rawrep(b))
    def record(a,b,ha,hb):
        v=move(a,ha)|move(b,hb)
        if v not in rep:
            paths={(d+1,min(2,k+h))for p,h in ((a,ha),(b,hb))for d,k in rawrep(p)if d<R}
            assert v==signature(paths);rep[v]=paths
        return v
    while True:
        H=sorted(set(rep)|{strong})
        for a,b in combinations_with_replacement(H,2):
            for h,ha,hb in [(0,0,0),(0,0,1),(0,1,0),(1,0,0)]:
                if ok(a,b,h):record(a,b,ha,hb)
        if len(rep)+1==len(H):break
    assert len(H)==29
    checked=set()
    def star(cost,ins,out):
        pairs=tuple(sorted(zip(ins,out)))
        assert 40*cost-sum(T.get(p,0)for p in pairs)>=1
        checked.add((cost,pairs))
    for ins in combinations_with_replacement(H,3):
        if all(not ((~v if v<0 else v)&pos(0,0))for v in ins):
            for outs in set(permutations([strong,strong,s1])):star(-6,ins,outs)
        for special in [(),(0,1),(1,2),(0,2)]:
            def h(i,j):return int(tuple(sorted((i,j)))==special)
            if not all(ok(ins[i],ins[j],h(i,j))for i,j in combinations(range(3),2)):continue
            out=[]
            for i in range(3):
                j,k=(i+1)%3,(i+2)%3
                out.append(record(ins[j],ins[k],h(i,j),h(i,k)))
            star(2 if special else 1,ins,out)
    assert len(checked)==4559
    print('29 semantic states, 4559 local stars; 40 times total charge >= order')
    return H,checked,T
if __name__=='__main__':verify()
