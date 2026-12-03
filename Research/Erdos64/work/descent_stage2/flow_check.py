"""Compile the portable C max-flow check, validate it by brute force, and test repairs."""
import argparse
from ctypes import CDLL, POINTER, c_int
from itertools import combinations
import json
from pathlib import Path
import shutil
import subprocess
import sys
from verify_realization import solve

HERE=Path(__file__).resolve().parent


def native():
    win=sys.platform.startswith('win')
    output=HERE/('patch_flow.dll' if win else 'patch_flow.so')
    src=HERE/'patch_flow.c'
    if not output.exists() or output.stat().st_mtime<src.stat().st_mtime:
        if win:
            lean=Path(subprocess.check_output(['elan','which','lean'],cwd=HERE.parent/'mathlib4',text=True).strip())
            lib=lean.parents[1]/'lib'
            cmd=[str(lean.parent/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(lib),'-L'+str(lib)]
        else:
            cmd=[shutil.which('cc') or 'cc','-O3','-shared','-fPIC']
        subprocess.run(cmd+[str(src),'-o',str(output)],check=True)
    f=CDLL(str(output)).patch_root
    f.argtypes=[c_int,c_int,POINTER(c_int),POINTER(c_int)]
    f.restype=c_int
    return f


def detect(graph, f):
    vs=sorted(graph);n=len(vs);idx={v:i for i,v in enumerate(vs)}
    edges=[(idx[v],idx[w]) for v in vs for w in graph[v] if v<w]
    arr=(c_int*(2*len(edges)))(*(v for e in edges for v in e));ans=(c_int*n)()
    r=f(n,len(edges),arr,ans)
    assert r>=-1
    if r<0:
        return None
    X={v for v,i in idx.items() if ans[i]}
    assert vs[r] in X and valid(graph,X)
    return X


def valid(g,X):
    return X and sum(max(0,len(g[v]&X)-1) for v in g.keys()-X)>=2*len(X)-1


def brute(f):
    count=0; yes=0
    for n in range(1,6):
        edges=list(combinations(range(n),2))
        for mask in range(1<<len(edges)):
            g={v:set() for v in range(n)}
            for i,(v,w) in enumerate(edges):
                if mask>>i&1: g[v].add(w); g[w].add(v)
            if max(map(len,g.values()))>3:continue
            expected=any(valid(g,{v for v in g if bits>>v&1}) for bits in range(1,1<<n))
            actual=detect(g,f) is not None
            assert expected==actual
            count+=1;yes+=actual
    # Additional positive bipartite inputs beyond the tiny enumeration.
    for c in (4,6,8):
        A=list(range(c));B=list(range(c,2*c))
        g={v:set() for v in A+B}
        for a in A:
            for j in (0,1,3):
                b=c+(a+j)%c;g[a].add(b);g[b].add(a)
        assert detect(g,f)
    print(f'brute agreement on every labeled subcubic graph on 1..5 vertices: {count}, positives {yes}')


def main(f,path):
    rows=json.loads(path.read_text())['B_neighbors_in_A'];m=len(rows);d=m-6
    cols=[[] for _ in rows]
    for b,row in enumerate(rows):
        for a in row:cols[a].append(b)
    total=0;found=0;root_total=0
    for side,rr in [('A',rows),('B',cols)]:
        bits=[sum(1<<v for v in r) for r in rr]
        lab=solve([r&((1<<d)-1) for r in bits[:d]],[r>>d for r in bits[:d]])+[1<<i for i in range(6)]
        for cut in range(1,64):
            g={v:set() for v,l in enumerate(lab) if (l&cut).bit_count()%2}
            for row in rr:
                retain=[v for v in row if v in g]
                if len(retain)==2:
                    x,y=retain; assert y not in g[x];g[x].add(y);g[y].add(x)
            roots=[v for v in range(d,m) if v in g]
            for pair in [None,*combinations(roots,2)]:
                if pair:
                    x,y=pair; assert y not in g[x];g[x].add(y);g[y].add(x)
                witness=detect(g,f); total+=1;root_total+=len(g)
                if witness:
                    found+=1
                    print(f'witness in {side}, cut {cut}, pair {pair}, size {len(witness)}',flush=True)
                if pair:g[x].remove(y);g[y].remove(x)
    print(f'{path.name}: {total} physical kernels with every optional apex edge, {found} successes, {root_total} possible branch roots.')


if __name__=='__main__':
    f=native();brute(f)
    main(f,Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'apex_short_free.json')
