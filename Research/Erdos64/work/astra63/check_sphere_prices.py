"""Actual interval lifts for the finite sphere and sparse sphere constructions.
The periodic arithmetic of a one-tip run and both endpoint layouts are checked.
No optimization or floating point computations are used.
"""
from random import Random
from collections import Counter

stat=Counter()
rng=Random(80233)
def one_case(r,allnames,kind):
    # Sixteen children. Label sets at a given height need not be equal
    # across children when the truncated count at that height is two.
    cap=[0]+[rng.randint(1,2) for i in range(1,r+1)]
    if sum(cap)<2:cap[1]=2
    base=1<<(10*r*r).bit_length()
    word=[]
    for i in range(16):
        pool=[]
        for h in range(1,r+1):
            if cap[h]==1:pool.append((h,0))
            else:
                a=2 if allnames else rng.randint(2,4)
                pool.extend((h,v)for v in range(a))
        row=(pool*(1+base//len(pool)))[:base]
        rng.shuffle(row)
        word.extend(row)
    H=sum(i*n for i,n in enumerate(cap))
    d=4*base-H
    assert 3*base<=d<4*base
    i=rng.randrange(d)
    if kind==0:
        word[i]=word[i+d]=word[i+2*d]=(1,0)
        ends=[i,i+2*d]
    else:
        word[i]=(1,0)
        word[i+d]=(1,1)if cap[1]>1 else (2,0)
        ends=[i,i+d]
    chosen={word[i],word[ends[1]]}
    a,b=ends
    extras=[]
    for h in range(1,r+1):
        pos=a+1
        while len([s for s in chosen if s[0]==h])<cap[h]:
            assert pos<b
            if word[pos][0]==h and word[pos]not in chosen:
                chosen.add(word[pos]);extras.append(pos)
            pos+=1
    assert len(chosen)==sum(cap)
    seq=[a]+sorted(extras)+[b]
    if kind:seq.append(a)
    assert len(seq)==sum(cap)+1
    assert len({word[s]for s in seq[:-1]})==len(seq)-1
    # Use a fresh copy of the line segment on EACH selected transition.
    # All named ends have the same identity throughout.
    path=[]
    for j,(u,v) in enumerate(zip(seq,seq[1:])):
        x,y=word[u],word[v]
        assert x!=y
        arm=[x]+[(j,'left',l)for l in range(1,x[0])]
        line=[(j,'line',l)for l in range(min(u,v),max(u,v)+1)]
        if v<u:line.reverse()
        arm2=[(j,'right',l)for l in range(1,y[0])]+[y]
        route=arm+line+arm2
        assert len(route)-1==x[0]+abs(u-v)+y[0]
        if path:
            assert path[-1]==route[0]
            path.extend(route[1:])
        else:path=route
    assert len(path)==8*base+1 and path[0]==path[-1]
    assert len(set(path))==len(path)-1
    stat['same endpoint' if not kind else 'distinct endpoints']+=1
    stat['arcs lifted']+=len(seq)-1
for h in range(1,10001):
    D=1<<(2*h).bit_length();jump=D-2*h
    assert 1<=jump<=2*h and (jump+2*h).bit_count()==1
for r in range(1,11):
    for allnames in (True,False):
        for kind in (0,1):
            for _ in range(10):one_case(r,allnames,kind)
print('one-label jump checks through 10000')
print(dict(sorted(stat.items())))
print('physical cycle assembly controls passed')
