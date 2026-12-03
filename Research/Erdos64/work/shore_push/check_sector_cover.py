"""Verify the fixed 990-site orbit-separating core directly from its voltage certificate."""

from itertools import product
from pathlib import Path
import json


def check():
    cert=json.loads(Path(__file__).with_name('sector_separating_cover.json').read_text())
    q=cert['q'];weights=cert['weights'];assert q==11
    perm=((0,2,1),(1,0,2),(1,2,0),(2,1,0))
    edges=[]
    for i,u,k in product(range(3),range(3),range(5)):
        for j in range(3):
            v=u if i*j==0 else perm[(i-1)*2+j-1][u]
            edges.append((15*i+5*u+k,15*j+5*v+(k+i*j)%5))
    edges.sort();assert len(edges)==len(weights)==135 and all(0<=w<q for w in weights)
    adj={v:{} for v in range(90)}
    lifted=[0]*(45*q)
    for (u,v),w in zip(edges,weights):
        adj[u][45+v]=w;adj[45+v][u]=-w
        for z in range(q):lifted[q*u+z]|=1<<(q*v+(z+w)%q)
    piv={}
    for r in lifted:
        while r:
            j=(r&-r).bit_length()-1
            if j not in piv:piv[j]=r;break
            r^=piv[j]
    assert len(lifted)-len(piv)==3
    edges_seen=0;rings=0
    for i,j in product(range(3),repeat=2):
        pool={v for v in adj if (v<45 and v//15!=i) or (v>=45 and (v-45)//15!=j)}
        unseen=pool.copy()
        while unseen:
            s=min(unseen);t=s;prev=None;vsum=0;length=0
            while True:
                unseen.remove(t);ns=pool.intersection(adj[t]);assert len(ns)==2
                z=min(ns-{prev});vsum+=adj[t][z];length+=1;prev,t=t,z
                if t==s:break
            assert length%20==0 and vsum%11==0
            edges_seen+=length;rings+=1
    assert rings==15 and edges_seen==4*len(edges)
    short=set()
    for s in adj:
        def visit(path,volt):
            t=path[-1]
            if len(path)>2 and s in adj[t] and path[1]<t:
                assert (volt+adj[t][s])%q and len(path)==6
                short.add(tuple(path))
            if len(path)<6:
                for z,w in adj[t].items():
                    if z>s and z not in path:visit(path+[z],volt+w)
        visit([s],0)
    assert len(short)==5
    # The stricter opposite cap uses connectivity after each single block deletion.
    for i,j in product(range(3),repeat=2):
        seen={0};stack=[0]
        while stack:
            u=stack.pop()
            for v in adj[u]:
                x,y=sorted((u,v))
                if (x//15,(y-45)//15)==(i,j) or v in seen:continue
                seen.add(v);stack.append(v)
        assert len(seen)==90
    print('15 unwrapped square-orbits, 5 short cycles broken, binary rank',len(piv),
          'of',len(lifted),'and all 9 block-deletion connectivity checks passed')


if __name__=='__main__':check()
