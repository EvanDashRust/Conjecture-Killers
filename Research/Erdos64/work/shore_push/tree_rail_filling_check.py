"""Physical-edge calibration of recursive bottom-to-top insertions in a node-dependent tree."""

import argparse
import json
from pathlib import Path


def permutation(levels,k):
    base=[1,3,0,2]
    assert k==len(base)
    result=[]
    for u in range(1<<levels):
        prefix=out=0
        for d in range(levels):
            bit=(u>>(levels-d-1))&1
            # Sibling nodes at odd depth take opposite flip decisions.
            flip=(prefix&1) if d%2 else prefix.bit_count()%2
            out=2*out+(bit^flip)
            prefix=2*prefix+bit
        local=base if u.bit_count()%2==0 else list(reversed(base))
        result.extend(k*out+v for v in local)
    assert sorted(result)==list(range(len(result)))
    return result


def verify(levels,rounds):
    k=4
    perm=permutation(levels,k)
    n=len(perm)
    inv=[0]*n
    for i,j in enumerate(perm):
        inv[j]=i
    occupied=set()
    inserts={}
    counts=[]
    def visit(start,size,depth):
        if depth==rounds:
            return
        # All labels in this bottom bin have unused images, regardless of their order.
        assert all(inv[b] not in occupied for b in range(start,start+size))
        sub=size//4
        target=[inv[b]//sub for b in range(start,start+size,sub)]
        assert len(target)==4 and len(set(target))==4
        choice=next(i for i in range(3) if abs(target[i]-target[i+1])>=2)
        edge=start+(choice+1)*sub-1
        assert edge%k==k-1 and edge not in inserts
        lo,hi=sorted((inv[edge],inv[edge+1]))
        assert hi-lo+1>=sub and occupied.isdisjoint(range(lo,hi+1))
        inserts[edge]=(inv[edge],inv[edge+1])
        occupied.update(range(lo,hi+1))
        if len(counts)<=depth:
            counts.append(0)
        counts[depth]+=1
        if depth+1==rounds:
            return
        fine=size//16
        assert fine>=k
        for b in range(start,start+size,fine):
            t=(inv[b]//fine)*fine
            if occupied.isdisjoint(range(t,t+fine)):
                visit(b,fine,depth+1)
    visit(0,n,0)
    # Build and check the full path in literal vertex labels: top i, bottom n+i.
    path=[]
    for b in range(n):
        path.append(n+b)
        if b in inserts:
            x,y=inserts[b]
            step=1 if x<y else -1
            path.extend(range(x,y+step,step))
    assert len(path)==len(set(path))==n+len(occupied)
    used_rungs=set()
    for a,b in zip(path,path[1:]):
        if (a<n)==(b<n):
            assert abs(a-b)==1
        else:
            t,bot=(a,b-n) if a<n else (b,a-n)
            assert perm[t]==bot
            used_rungs.add(t//k)
    actual_edges={tuple(sorted(e)) for e in zip(path,path[1:])}
    live=0
    for u in range(0,n,k):
        if u//k in used_rungs:
            continue
        b=(perm[u]//k)*k+n
        if all((u+i,u+i+1) in actual_edges and (b+i,b+i+1) in actual_edges for i in range(k-1)):
            live+=1
    assert live>=len(occupied)/k-2*len(inserts)
    return dict(levels=levels,vertices_per_rail=n,operations_by_round=counts,
                top_vertices_added=len(occupied),total_simple_path_edges=len(path)-1,
                untouched_rung_cells_traversed_on_both_rails=live)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",type=Path)
    args=parser.parse_args()
    report=[verify(8,2),verify(12,3),verify(16,4)]
    if args.check:
        assert report==json.loads(args.check.read_text(encoding="utf8"))
        print("Verified three literal paths, every matched rung, and eligibility of double-used cells.")
    else:
        print(json.dumps(report,indent=2))
