"""Construct the fixed odd cover that separates marked edges in every square sector."""

from itertools import combinations
from pathlib import Path
import json,random
from nine_square_voltage import model,kernel


def data():
    square=((0,2,1),(1,0,2),(1,2,0),(2,1,0));m=45
    rows=model(3,square,5)
    return m,[(u,v) for u,r in enumerate(rows) for v in range(m) if r>>v&1]


def cycles_from(m,edges,cap=None):
    adj=[[] for _ in range(2*m)]
    for i,(u,v) in enumerate(edges):adj[u].append((m+v,i));adj[m+v].append((u,i))
    found=[]
    for u,ns in enumerate(adj):
        used={u};p=[]
        def visit(t):
            for z,i in adj[t]:
                if z==u:
                    if len(p)>=3 and p[0]<i:found.append([*p,i])
                elif z>u and z not in used and (cap is None or len(p)+1<cap):
                    used.add(z);p.append(i);visit(z);p.pop();used.remove(z)
        visit(u)
    return found


def equations(m,edges):
    result=[]
    for i in range(3):
        for j in range(3):
            idx=[k for k,(u,v) in enumerate(edges) if u//15!=i and v//15!=j]
            for loop in cycles_from(m,[edges[k] for k in idx]):
                result.append([idx[k] for k in loop])
    return result


def null_mod(words,n,prime):
    mat=[]
    for w in words:
        r=[0]*n
        for j,i in enumerate(w):r[i]=(-1)**j%prime
        mat.append(r)
    piv=[]
    for k in range(n):
        j=next((j for j in range(len(piv),len(mat)) if mat[j][k]),None)
        if j is None:continue
        i=len(piv);piv.append(k);mat[i],mat[j]=mat[j],mat[i]
        inv=pow(mat[i][k],-1,prime);mat[i]=[v*inv%prime for v in mat[i]]
        for j,r in enumerate(mat):
            if i!=j and r[k]:mat[j]=[(v-r[k]*w)%prime for v,w in zip(r,mat[i])]
    return mat[:len(piv)],piv


def voltage(w,weights,q):return sum((-1)**j*weights[k] for j,k in enumerate(w))%q


def cover_rows(m,edges,weights,q):
    rows=[0]*(m*q)
    for (u,v),w in zip(edges,weights):
        for k in range(q):rows[u*q+k]|=1<<(v*q+(k+w)%q)
    return rows


def build():
    m,edges=data();q=11;rings=equations(m,edges);short=cycles_from(m,edges,6)
    mat,piv=null_mod(rings,len(edges),q);rng=random.Random(64064)
    print('base square rings',len(rings),'cycle constraints rank',len(piv),'short base cycles',len(short),flush=True)
    for it in range(1000):
        w=[rng.randrange(q) if j not in piv else 0 for j in range(len(edges))]
        for k,row in zip(piv,mat):w[k]=-sum(a*b for a,b in zip(row,w))%q
        assert all(voltage(L,w,q)==0 for L in rings)
        if any(voltage(L,w,q)==0 for L in short):continue
        if len(kernel(cover_rows(m,edges,w,q)))!=3:continue
        dest=Path(__file__).with_name('sector_separating_cover.json');dest.write_text(json.dumps({'q':q,'weights':w},separators=(',',':'))+'\n')
        print('verified working cover at trial',it,'order',2*m*q,flush=True);return
    raise ValueError('no cover found')


if __name__=='__main__':build()
