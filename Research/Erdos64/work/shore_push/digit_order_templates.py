"""Four-rung physical templates and a cycle on the high-girth XOR strip."""

import argparse
from itertools import combinations
import json
from pathlib import Path


def four_geometry(top,bottom):
    order=sorted(range(4),key=bottom.__getitem__)
    low=sorted(bottom)
    if set(order[:2]) in ({0,1},{2,3}):
        return None
    s=(-1,1,-1,1)
    t=[0]*4
    for j,a in enumerate(order):
        t[a]=s[j]
    total=top[1]-top[0]+top[3]-top[2]+low[1]-low[0]+low[3]-low[2]
    return total,s,t


def table():
    out={}
    for mask in (2,3,4,5):
        values={}
        for points in combinations(range(16),4):
            images=[i^mask for i in points]
            geo=four_geometry(points,images)
            if not geo:
                continue
            total,s,t=geo
            if sum(i==j for i,j in zip(s,t))!=2:
                continue
            a,b,c,d=points
            x,y,z,w=sorted(images)
            reserve=next((i for i in range(16) if (a<i<b or c<i<d)
                          and (x<(i^mask)<y or z<(i^mask)<w)),None)
            if reserve is not None:
                values.setdefault(total,dict(top=points,private_bin=reserve))
        out[mask]=dict(sorted(values.items()))
    return out


def physical_cycle(q):
    k=len(q)
    bins=1024
    mask=sum(1<<i for i in range(1,10,2))
    group=bins//16*k
    def mate(x):
        block,offset=divmod(x,k)
        return (block^mask)*k+q[offset]
    # Find an exact cycle using four marked bins, with both matchings
    # physically attached to a single circuit. Store paths by their intervals.
    D=2**17
    for points in combinations(range(16),4):
        images=[i^(mask//64) for i in points]
        geo=four_geometry(points,images)
        if not geo:
            continue
        T,s,t=geo
        if abs(T*group-D)>2*group or sum(a==b for a,b in zip(s,t))!=2:
            continue
        vals=[]
        for i,si,ti in zip(points,s,t):
            vals.append({si*x+ti*mate(x):x for x in range(i*group,(i+1)*group)})
        for first in sorted(vals[0])[::max(1,len(vals[0])//16)]:
            for second in sorted(vals[1])[::max(1,len(vals[1])//16)]:
                rem=D-4-first-second
                for third,u in vals[2].items():
                    if rem-third not in vals[3]:
                        continue
                    top=[vals[0][first],vals[1][second],u,vals[3][rem-third]]
                    return dict(upper=top,lower=[mate(x) for x in top],
                                rail_sites=k*bins,mask=mask,cycle_length=D)
    raise ValueError('no four-rung physical witness in the specified bins')


def verify_walk(record,q):
    # Expand the physical walk literally with top [0,N), bottom [N,2N).
    N,k=record['rail_sites'],len(q)
    A=record['upper']
    B=record['lower']
    assert len(set(A))==len(set(B))==4
    assert all(b==(a//k^record['mask'])*k+q[a%k] for a,b in zip(A,B))
    segments={}
    for off,sites in ((0,sorted(A)),(N,sorted(B))):
        for i,j in (sites[:2],sites[2:]):
            segments[i+off]=j+off
            segments[j+off]=i+off
    rungs={x:y+N for x,y in zip(A,B)}
    rungs.update({y+N:x for x,y in zip(A,B)})
    root=A[0]
    pos=root
    seen=set()
    while True:
        target=segments[pos]
        step=1 if target>pos else -1
        for vertex in range(pos,target+step,step):
            assert vertex not in seen and 0<=vertex<2*N
            seen.add(vertex)
        pos=rungs[target]
        if pos==root:
            break
    assert len(seen)==record['cycle_length'] and len(seen)&(len(seen)-1)==0


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',type=Path)
    args=parser.parse_args()
    q=json.loads(Path(__file__).with_name('xor_cell_endpoint_gap.json').read_text())['cell']['bottom_offsets']
    w=physical_cycle(q)
    verify_walk(w,q)
    data=json.dumps(dict(mixed_templates=table(),high_girth_strip=w),indent=2)
    if args.check:
        assert json.loads(data)==json.loads(args.check.read_text())
        print('Verified four-bit template menus and all 131,072 vertices of the physical cycle.')
    else:
        print(data)
