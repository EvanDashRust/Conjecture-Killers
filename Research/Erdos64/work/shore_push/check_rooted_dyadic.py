"""Replay the rooted octagon mechanism, including one actual six-port splice."""

from pathlib import Path
import json
from nine_square_voltage import kernel,model
from three_switch_checks import label

HERE=Path(__file__).parent


def adjacency(m,edges):
    adj=[set() for _ in range(2*m)]
    for x,y in edges:adj[x].add(m+y);adj[m+y].add(x)
    return adj


def check_girth(adj):
    for s in range(len(adj)):
        def paths(P):
            v=P[-1]
            if len(P)>2 and s in adj[v]:raise AssertionError(('short cycle',P))
            if len(P)<6:
                for w in adj[v]:
                    if w>s and w not in P:paths([*P,w])
        paths([s])


def check():
    base=model(3,((0,2,1),(1,0,2),(1,2,0),(2,1,0)))
    edges=[(x,y) for x,r in enumerate(base) for y in range(9) if r>>y&1]
    charges={(6,8),(0,0),(1,1)}
    step=sorted((2*x+k,2*y+(k+((x,y) in charges))%2) for x,y in edges for k in range(2))
    a=json.loads((HERE/'rooted_dyadic_core.json').read_text());r=a['q'];assert r==7
    assert len(a['volts'])==len(step) and all(0<=w<r for w in a['volts'])
    E=[(r*x+k,r*y+(k+w)%r) for (x,y),w in zip(step,a['volts']) for k in range(r)]
    m=126;adj=adjacency(m,E);check_girth(adj)
    assert len(kernel([sum(1<<(v-m) for v in adj[u]) for u in range(m)]))==3
    px=[label(i//14,153) for i in range(m)];py=[label(i//14,202) for i in range(m)]
    lab=px+py
    flag=next((x,m+y) for x,y in E if px[x]==py[y]==4)
    s=flag[0];pred=s;v=flag[1];R=[s]
    while v!=s:
        R.append(v);w,=[u for u in adj[v]-{pred} if lab[u]&4];pred,v=v,w
    assert len(set(R))==len(R)==8
    bonds=[next((x,y) for x,y in E if (px[x],py[y])==t and not {x,m+y}.intersection(R)) for t in [(2,1),(1,2),(6,6)]]
    q=24
    clean={(q*x+i,q*y+(i+((x,y) in bonds))%q) for x,y in E for i in range(q)}
    d=json.loads((HERE/'mutual_girth10.json').read_text());b=len(d['cols']);n=b+q*m
    full={(x,y) for x,ys in enumerate(d['cols']) for y in ys}|{(b+x,b+y) for x,y in clean}
    for j,((x,y),(X,Y)) in enumerate(zip([(117,43),(115,45),(131,107)],bonds)):
        k=j*q//3;xx=b+q*X+k;yy=b+q*Y+(k+1)%q
        assert (d['xlabels'][x],d['ylabels'][y])==(px[X],py[Y])
        full.remove((x,y));full.remove((xx,yy));full.update(((x,yy),(xx,y)))
    labels_x=d['xlabels']+[p for p in px for _ in range(q)]
    labels_y=d['ylabels']+[p for p in py for _ in range(q)]
    active={(x,n+y) for x,y in full if labels_x[x]&labels_y[y]&4}|{(2,n+2)}
    star=[set() for _ in range(2*n)]
    for x,y in active:star[x].add(y);star[y].add(x)
    assert all(len(ns) in (0,2) for ns in star)
    viewed=set()
    for k in range(q):
        V=[b+q*v+k if v<m else n+b+q*(v-m)+k for v in R]
        assert not viewed.intersection(V);viewed.update(V)
        assert all(star[v]=={V[i-1],V[(i+1)%8]} for i,v in enumerate(V))
        assert any((labels_x[x],labels_y[y-n])==(4,4) for x in V if x<n for y in star[x])
    print('252-site core girth at least 7, corank 3, marked BC octagon',R)
    print('uniform voltage bonds',bonds,'and actual rooted-pole order',2*n,'disjoint physical octagons',q)


if __name__=='__main__':check()
