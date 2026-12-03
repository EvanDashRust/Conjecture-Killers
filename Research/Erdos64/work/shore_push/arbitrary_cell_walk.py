"""Make an exact odd correction on a scrambled nonhierarchical physical strip."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


def certify(q):
    k=len(q)
    blocks=127
    p=[(47*i+8)%blocks for i in range(blocks)]
    # Check simplicity of the macro permutation in its two linear orders.
    assert all(max(p[i:i+l])-min(p[i:i+l])+1!=l
               for l in range(2,blocks) for i in range(blocks-l+1))
    n=k*blocks
    def mate(x):
        b,z=divmod(x,k)
        return k*p[b]+q[z]
    inv={y:x for x,y in enumerate(q)}
    moves={}
    for i,j in combinations(range(k),2):
        gain=2+abs(inv[i]-inv[j])-(j-i)
        if gain>0:
            moves.setdefault(gain,(i,j))
    D=16384
    marked=[(k*i+(i%k),mate(k*i+(i%k))) for i in range(blocks)]
    def choose():
        for (l,y),(r,z) in combinations(marked,2):
            lo,hi=sorted((y,z))
            length=r-l+hi-lo+2
            if length%2!=1 or not 900<D-length<2600 or hi-lo<=r-l:
                continue
            # Insert a genuine external two-rung detour outside the used upper arc.
            for (a,c),(b,d) in combinations(marked,2):
                if not (b<l or a>r) or not lo<min(c,d)<=max(c,d)<hi:
                    continue
                gain=b-a-abs(c-d)+2
                if gain<=0 or gain%2 or not 100<=D-length-gain<=500:
                    continue
                sources=[i for i in range(blocks)
                         if lo<k*p[i] and (p[i]+1)*k-1<hi
                         and ((p[i]+1)*k-1<min(c,d) or k*p[i]>max(c,d))
                         and ((i+1)*k-1<l or k*i>r)
                         and ((i+1)*k-1<a or k*i>b)]
                if len(sources)>=5:
                    return (l,r,lo,hi,a,b,c,d,length,gain,sources)
        raise AssertionError('no calibration anchors')
    l,r,lo,hi,a,b,c,d,L,g,sources=choose()
    target=D-L-g
    # Use several small independently selectable changes to reproduce the odd remainder.
    reach={0:[]}
    for i in sources:
        additions={}
        for s,seq in reach.items():
            for v,(u,w) in moves.items():
                if 2<=v<=73 and s+v<=target and s+v not in reach:
                    additions.setdefault(s+v,seq+[(i,u,w,v)])
        reach.update(additions)
        if target in reach:
            break
    selected=reach[target]
    assert target%2 and sum(x[3] for x in selected)==target
    # Reconstruct and walk the actual edge union independently of the gain table.
    edges=set()
    def add(x,y):
        e=tuple(sorted((x,y)))
        assert x!=y and e not in edges
        edges.add(e)
    def rail(x,y,off):
        for u in range(min(x,y),max(x,y)):
            add(off+u,off+u+1)
    def bridge(x):
        add(x,n+mate(x))
    edits=[(min(c,d),max(c,d),a,b)]
    for i,u,w,v in selected:
        edits.append((k*p[i]+u,k*p[i]+w,k*i+inv[u],k*i+inv[w]))
    rail(l,r,0)
    bridge(l)
    bridge(r)
    cur=lo
    for u,w,x,y in sorted(edits):
        assert cur<u<w<hi and {mate(x),mate(y)}=={u,w}
        rail(cur,u,n)
        rail(x,y,0)
        bridge(x)
        bridge(y)
        cur=w
    rail(cur,hi,n)
    adj={}
    for x,y in edges:
        assert 0<=x<y<2*n
        if x<n<=y:
            assert mate(x)==y-n
        else:
            assert y==x+1
        adj.setdefault(x,[]).append(y)
        adj.setdefault(y,[]).append(x)
    assert all(len(row)==2 for row in adj.values())
    start=min(adj)
    walk=[start]
    last,pos=start,min(adj[start])
    while pos!=start:
        walk.append(pos)
        u,w=adj[pos]
        last,pos=pos,w if u==last else u
    assert len(set(walk))==len(walk)==len(adj)==len(edges)==D
    return dict(rail_sites=n,macro_blocks=blocks,macro_multiplier=47,macro_offset=8,
                upper_anchors=[l,r],lower_anchors=[lo,hi],baseline=L,
                outside_detour=dict(upper=[a,b],lower=[c,d],gain=g),
                singleton_cells_available=len(sources),odd_remainder=target,
                local_corrections=selected,cycle_length=D,
                walk_sha256=sha256(','.join(map(str,walk)).encode()).hexdigest())


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',type=Path)
    args=parser.parse_args()
    q=json.loads(Path(__file__).with_name('xor_cell_endpoint_gap.json').read_text())['cell']['bottom_offsets']
    data=json.dumps(certify(q),indent=2)
    if args.check:
        assert json.loads(data)==json.loads(args.check.read_text())
        print('Verified simple macro order, odd correction, and full 16,384-edge physical circuit.')
    else:
        print(data)
