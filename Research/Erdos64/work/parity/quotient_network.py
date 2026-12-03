"""Recover nested triangles and check spectra directly against actual graph6s."""
import argparse,json,random
from collections import Counter
from itertools import combinations
from pathlib import Path
from pole_covers import graph6,bits,wiring


def decompose(g):
    part=[{i} for i in range(len(g))];adj=g[:];rounds=[]
    for _ in range(3):
        tr=[(a,b,c) for a,row in enumerate(adj) for b in bits(row) if b>a for c in bits(row&adj[b]) if c>b]
        used={v for t in tr for v in t};assert len(used)==len(tr)*3
        group=tr+[(i,) for i in range(len(adj)) if i not in used]
        index={v:k for k,t in enumerate(group) for v in t};qa=[0]*len(group)
        for a,row in enumerate(adj):
            for b in bits(row):
                if index[a]!=index[b]:qa[index[a]]|=1<<index[b]
        adj=qa;part=[set().union(*(part[i] for i in t)) for t in group]
        rounds.append((len(adj),len(tr),dict(Counter(map(len,part)))))
    partmap={v:k for k,P in enumerate(part) for v in P}
    ext={(partmap[a],partmap[b]):(a,b) for a,row in enumerate(g) for b in bits(row) if partmap[a]!=partmap[b]}
    assert len(ext)==3*len(adj) and all(row.bit_count()==3 for row in adj)
    return adj,part,ext,rounds


def path_list(g,S,a,b):
    out=[]
    def visit(p):
        if p[-1]==b:out.append(tuple(p));return
        for j in bits(g[p[-1]]):
            if j in S and j not in p:visit(p+[j])
    visit([a]);return out


def cycle_space(g,n=32,seed=640078):
    Q,part,ext,rounds=decompose(g);rng=random.Random(seed)
    local={};spectra=[]
    for v,S in enumerate(part):
        sets=[]
        for a,b in combinations(bits(Q[v]),2):
            P=path_list(g,S,ext[v,a][0],ext[v,b][0])
            local[v,a,b]=P;local[v,b,a]=[p[::-1] for p in P]
            sets.append(sorted(set(map(len,P))))
        spectra.append(sets)
    rings=[]
    def cy(p):
        v=p[-1]
        if len(p)>=3 and Q[v]>>p[0]&1 and p[1]<v:rings.append(tuple(p))
        for j in bits(Q[v]):
            if j>p[0] and j not in p:cy(p+[j])
    for v in range(len(Q)):cy([v])
    # The 450-vertex file needs only the module audit, not ring enumeration.
    tree,ch=wiring(g);edge={e:i for i,e in enumerate(ch)}
    basis={};saved=[];used=0
    for _ in range(20000):
        p=rng.choice(rings);O=[local[v,p[i-1],p[(i+1)%len(p)]] for i,v in enumerate(p)]
        possible=[{0}]
        for opts in reversed(O):
            possible.append({len(path)+t for path in opts for t in possible[-1] if len(path)+t<=n})
        if n not in possible[-1]:continue
        w=[];remain=n
        for i,opts in enumerate(O):
            path=rng.choice([path for path in opts if remain-len(path) in possible[-2-i]])
            w.extend(path);remain-=len(path)
        assert len(w)==len(set(w))==n
        m=0
        for a,b in zip(w,w[1:]+w[:1]):
            assert g[a]>>b&1
            e=(min(a,b),max(a,b))
            if e in edge:m^=1<<edge[e]
        used+=1
        while m and m.bit_length() in basis:m^=basis[m.bit_length()]
        if m:
            basis[m.bit_length()]=m;saved.append(w)
            if len(saved)==len(ch)-1:break
    return dict(seed=seed,length=n,trial_cycles=used,rounds=rounds,parts=list(map(sorted,part)),
        quotient=[list(bits(r)) for r in Q],spectra=spectra,rank=len(saved),cycle_rank=len(ch),cycles=saved)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('src',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();g=graph6(a.src.read_text().strip())
    if len(g)>100:
        q,P,ext,r=decompose(g)
        spec=[[sorted(set(len(p)-1 for p in path_list(g,S,ext[v,x][0],ext[v,y][0]))) for x,y in combinations(bits(q[v]),2)] for v,S in enumerate(P)]
        assert all(sorted(a)==[[*range(3,15)],[*range(3,15)],[*range(5,15)]] for a in spec)
        d=dict(rounds=r,parts=list(map(sorted,P)),quotient=[list(bits(row)) for row in q],spectra=spec)
    else:d=cycle_space(g)
    a.out.write_text(json.dumps(d));print(d['rounds'],d.get('rank'),d.get('cycle_rank'))
