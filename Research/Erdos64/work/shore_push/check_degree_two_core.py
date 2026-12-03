"""Check the separated 17-cover for square and Hamilton-hexagon base patterns."""

from itertools import permutations,product
from pathlib import Path
import json


def check():
    d=json.loads(Path(__file__).with_name('degree_two_separating_cover.json').read_text());q=d['q'];assert q==17
    perms=[[tuple(range(3))]*3,[(0,1,2),(0,2,1),(1,0,2)],[(0,1,2),(1,2,0),(2,1,0)]]
    edges=sorted((15*i+5*u+h,15*j+5*perms[i][j][u]+(h+i*j)%5) for i,j,u,h in product(range(3),range(3),range(3),range(5)))
    weights=d['weights'];assert len(edges)==len(weights)==135
    mat=[0]*(45*q)
    for (x,y),v in zip(edges,weights):
        for h in range(q):mat[x*q+h]|=1<<(y*q+(h+v)%q)
    piv={}
    for r in mat:
        while r:
            i=r.bit_length()-1
            if i not in piv:piv[i]=r;break
            r^=piv[i]
    assert len(piv)==len(mat)-3
    patterns=[{(i,j) for i,j in product(range(3),repeat=2) if i!=g and j!=h} for g,h in product(range(3),repeat=2)]
    patterns.extend({(i,j) for i,j in product(range(3),repeat=2) if j!=p[i]} for p in permutations(range(3)))
    rings=0
    for pattern in patterns:
        adj={}
        for (x,y),v in zip(edges,weights):
            if (x//15,y//15) in pattern:
                adj.setdefault(x,{})[45+y]=v;adj.setdefault(45+y,{})[x]=-v
        assert all(len(ns)==2 for ns in adj.values());u=set(adj)
        while u:
            s=next(iter(u));z=s;last=None;v=0
            while True:
                u.remove(z);w=min(set(adj[z])-{last});v+=adj[z][w];last,z=z,w
                if z==s:break
            assert v%q==0;rings+=1
    assert rings==37
    C=[0,45,47,116,114,69,71,2]
    signs=[(-1)**i for i in range(8)]
    assert sum(s*weights[j] for s,j in zip(signs,C))%q==0
    W=[[74,1,2],[4,8,16],[32,64,128]]
    assert sum(s*W[edges[j][0]//15][edges[j][1]//15] for s,j in zip(signs,C))==0
    sums=[sum(W[i][p[i]] for i in range(3)) for p in permutations(range(3))]
    assert len(set(sums))==6 and max(sums)==sums[0]
    print('17-cover corank 3; 37 ordinary sector rings and chosen C8 all have zero shift; prime weights',sums)


if __name__=='__main__':check()
