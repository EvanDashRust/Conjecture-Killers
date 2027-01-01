"""Challenge the two-motion rule and the licensed suffix on explicit trees."""
from collections import defaultdict
from itertools import product
from math import isqrt
from random import Random


def step(state, v, cut, cap, a):
    # m, D and A are powers of two, stored as exponents here.
    m = v.bit_length()-1
    cells = [(m,j) for j in range(m+a,cap+1) if 2**j < cut]
    lim = {c: isqrt((1 << (c[1]-c[0]))-1)+1 for c in cells}
    trigger = next((c for c in cells if state[c]>=lim[c]),None)
    for c in cells:
        state[c] = 0 if trigger else state[c]+1
        assert 0 <= state[c] <= lim[c]
    return trigger


def run(seq, a, cap):
    state = defaultdict(int)
    return [(v,t,step(state,v,t,cap,a)) for v,t in seq]


def segments(log, a, cap, all_segments=True):
    tests = 0
    root = 1 << (a//2)
    assert a%2==0
    # A and the entire comparison are exact integers.
    for j in range(a,cap+1):
        H = 1 << j
        for x in range(len(log)) if all_segments else [len(log)-1]:
            total = cost = 0
            for i in range(x,-1,-1):
                v,th,trig = log[i]
                if v*(root**2)>H or (trig and th>H):
                    break
                total += v
                if trig or th>H:
                    cost += v
                assert cost*root**2 <= (8*total+16*H)*root + 8*H
                if H<=2*total and a>=20:
                    assert 2*cost<=total
                tests += 1
    return tests


def counter_cases():
    n = tests = 0
    for seq in product(((1,1),(1,3),(1,32),(2,9),(3,8),(5,32)),repeat=6):
        traces = run(seq,0,5)
        tests += segments(traces,0,5)
        n += 1
    print("short histories",n,"eligible segments",tests)


def adversarial():
    rng=Random(117578)
    tests=trips=critical=severe=0
    for a in (2,6,12,20):
        for scenario in range(7):
            state=defaultdict(int)
            cap=a+16
            log=[]
            p=1
            for i in range(16000):
                k=rng.randrange(1,9) if scenario<3 else 2
                if scenario==5:
                    k=(i & -i).bit_length() if i else 1
                v=(1<<k)+rng.randrange(1<<k)
                t=(1 << (a+k+rng.randrange(1,7)))+rng.choice((0,1))
                if scenario==1:
                    t=(1<<cap)+1
                if scenario==3:
                    t=1 << (a+3+(i//30)%5)
                if scenario==4:
                    # Vary the threshold in response to a reset approaching.
                    t=(1 << (a+3))+int(state[k,k+a] >= (1 << (a//2))-1)
                if scenario==6:
                    t=(1 << (a+3))+1 if i%8192<3000 else (1 << (a+3))
                trig=step(state,v,t,cap,a)
                log.append((v,t,trig))
                if trig:
                    trips+=1
                    critical += a==20
                if i%1327==0 and i>0:
                    tests+=segments(log,a,cap,False)
            tests+=segments(log,a,cap,False)
            if a==20:
                j=a+3
                total=0
                for v,t,trig in reversed(log):
                    if (v<<a)>(1<<j) or (trig and t>1<<j):
                        break
                    total+=v
                severe+=int((1<<j)<=2*total)
    # At the scale needed for the theorem, a much longer path can spend
    # almost all its moves at the same small size.
    a=20
    L=1<<19
    for X in (2**20,2**20+1,2**21+1):
        state=defaultdict(int)
        bad=0
        H=1<<21
        for i in range(L+1):
            trig=step(state,1,X,21,a)
            if trig and X>H:
                bad=0
            elif trig or X>H:
                bad+=1
        assert bad*2<L
        severe+=1
    assert critical>0
    print("varied lengths, eligible suffixes",tests,"resets",trips,
          "at A=2^20",critical,"long controls",severe)


def sample_tree(rng,depth,parts,memo):
    m=rng.randrange(10,50)
    coords=sorted(rng.sample(range(1,m+1),rng.randrange(3,6)))
    idx=len(memo)
    memo.append((m,{}))
    witnesses={}
    for x in coords:
        if depth and rng.randrange(6):
            child=sample_tree(rng,depth-1,parts,memo)
            candidates=memo[child][1]
        else:
            price=rng.choice((8,16,32,64,128,256,512,1024,2048))
            child=None
            candidates={len(parts):(price,0)}
        r=min((b for b,c in candidates.values() if c<=b),default=10**8)
        if child is None:
            parts.append((idx,x,None,r,len(parts)))
        else:
            parts.append((idx,x,child,r,None))
        for i,(b,c) in candidates.items():
            assert i not in witnesses
            witnesses[i]=b,c+x
    memo[idx]=(m,witnesses)
    return idx


def trees():
    # These use deliberately tiny parameters, and make no assumption of
    # density or dyadic avoidance. Check r and the private path geometry.
    rng=Random(748204)
    failures=success=branches=earlier=0
    for _ in range(200):
        parts=[]
        memo=[]
        v=sample_tree(rng,4,parts,memo)
        rows=defaultdict(list)
        for z,x,ch,r,i in parts:
            rows[z].append((x,ch,r,i))
        state=defaultdict(int)
        trace=[]
        while True:
            m=memo[v][0]
            a=rows[v]
            j=max(a[:-1],key=lambda rec:rec[2])
            reset=step(state,m,j[2],13,0)
            x,ch,r,i=j if reset else a[-1]
            trace.append((v,x,r,j[2],reset))
            if ch is None:
                break
            v=ch
        h,l=memo[0][1][i]
        assert l==sum(x for _,x,_,_,_ in trace)
        if l<=h:
            success+=1
            assert all(r<=h for _,_,r,_,_ in trace)
            continue
        failures+=1
        H=1<<(h-1).bit_length()
        covered=0
        labels=set()
        for v,x,r,t,reset in reversed(trace):
            assert r<=h
            assert not reset or t<=H
            if not reset and t<=H:
                for y,w,s,key in rows[v][:-1]:
                    assert y<x and s<=H
                    names={key} if w is None else set(memo[w][1])
                    assert not names & labels and i not in names
                    labels |= names
                    earlier+=1
            covered+=x
            branches+=1
            if covered>=h:
                break
        assert covered>=h
    assert failures and success and earlier
    print("synthetic trees, short final path",success,"longer final path",failures,
          "suffix moves",branches,"private earlier branches",earlier)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counter_cases()
    adversarial()
    trees()
