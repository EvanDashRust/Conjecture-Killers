"""Independent exact checker on a bare cubic adjacency list; no module data."""
import argparse,json
from pathlib import Path


def check(rows,L):
    n=len(rows);half=L//2;g=[sum(1<<u for u in row) for row in rows]
    assert L>=4 and L%2==0 and all(len(row)==len(set(row))==3 for row in rows)
    assert all(v!=u and 0<=u<n and v in rows[u] for v,row in enumerate(rows) for u in row)
    paths=pairs=0
    for root in range(n-L+1):
        buckets=[[] for _ in g];allowed=~((2<<root)-1)
        def walk(v,depth,interior):
            nonlocal paths,pairs
            if depth==half:
                paths+=1
                for seen in buckets[v]:
                    pairs+=1
                    if not interior&seen:return True
                buckets[v].append(interior);return False
            if depth:interior|=1<<v
            options=g[v]&allowed&~interior
            while options:
                bit=options&-options;options-=bit
                if walk(bit.bit_length()-1,depth+1,interior):return True
            return False
        if walk(root,0,0):return dict(length=L,present=True,halfpaths=paths,comparisons=pairs)
    return dict(length=L,present=False,halfpaths=paths,comparisons=pairs)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('graph',type=Path);ap.add_argument('lengths',type=int,nargs='+')
    ap.add_argument('--out',type=Path);a=ap.parse_args()
    assert __debug__
    g=json.loads(a.graph.read_text())['adj'];res=[]
    for L in a.lengths:
        r=check(g,L);res.append(r);print(len(g),r,flush=True)
    if a.out:a.out.write_text(json.dumps(res))
