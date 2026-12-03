"""Small positive and negative controls with a separate graph generator.

The reference generator adds edges without a connected BFS ordering. At
each full-vertex stage, canonicalize the partial graph with the root marked
and the processed vertices given a separate color. For each terminal graph,
cycle lengths and marked cycles are computed by an independent DFS.
"""
import ctypes as ct
import importlib.util
import itertools
import os
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'deps'))
import igraph

spec=importlib.util.spec_from_file_location('seed',base/'2026-11-28_root_seed.py')
seed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)

def canonical(n, edges, colors):
    g=igraph.Graph(n,edges)
    order=g.canonical_permutation(color=colors)
    return tuple(colors[i] for i in order),tuple(sorted(g.permute_vertices(order).get_edgelist()))

def build_reference(n):
    """All connected simple rooted graphs with one degree 2 and all others 3."""
    seen=set()
    answer={}
    def visit(edges,color):
        key=canonical(n, edges, color)
        if key in seen: return
        seen.add(key)
        deg=[0]*n
        adj=[set() for _ in range(n)]
        for a,b in edges:
            deg[a]+=1;deg[b]+=1
            adj[a].add(b);adj[b].add(a)
        degree=lambda i: 2 if i==0 else 3
        rem=[i for i in range(n) if color[i] not in (2,3)]
        if not rem:
            if igraph.Graph(n,edges).is_connected():
                answer[canonical(n,edges,[1]+[0]*(n-1))]=adj
            return
        a=max(rem,key=lambda x: (deg[x],-x))
        more=[j for j in rem if j!=a and j not in adj[a] and deg[j]<degree(j)]
        for chunk in itertools.combinations(more,degree(a)-deg[a]):
            nc=color.copy()
            nc[a]=3 if a==0 else 2
            visit(edges+[(a,j) for j in chunk],nc)
    visit([], [1]+[0]*(n-1))
    return answer

def cycles(adj):
    out=[]
    for root in range(len(adj)):
        def dfs(path):
            for j in adj[path[-1]]:
                if j==root and len(path)>2 and path[1]<path[-1]: out.append(path)
                if j>root and j not in path: dfs(path+(j,))
        dfs((root,))
    return out

def native_graphs(n, mask, size, triangle, prior):
    collection=set()
    cback=ct.CFUNCTYPE(None,ct.c_int,ct.POINTER(ct.c_ulonglong))
    @cback
    def record(order, nb):
        edges=[(a,b) for a in range(order) for b in range(a) if nb[a]&(1<<b)]
        collection.add(canonical(n,edges,[1]+[0]*(n-1)))
    ctl=ct.CDLL(str(base/'2026-11-28_root_control.dll'))
    ctl.set_emit.argtypes=[cback]
    ctl.set_emit(record)
    ctl.census.argtypes=[ct.POINTER(seed.Census)]
    state=seed.Census(n=n,seed=size,triangle=triangle,budget=1<<50,
        lengths=sum(1<<k for k in mask),rootForbidden=sum(1<<k for k in prior))
    ctl.census(state)
    assert not state.stopped
    return collection

def build_control_dll():
    orig=(base/'2026-11-28_root_seed.c').read_text()
    orig=orig.replace('static int idx(','''
static void (*emit)(int,bits*);
__declspec(dllexport) void set_emit(void (*fn)(int,bits*)) {emit=fn;}
static int idx(''')
    orig=orig.replace('++s->complete;', '++s->complete; if(emit) emit(known,s->adj);')
    cp=base/'2026-11-28_root_control.c'
    cp.write_text(orig)
    tool=Path(subprocess.check_output(['lean','+leanprover/lean4:v4.36.0','--print-prefix'],text=True).strip())
    subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld',
                    '-B'+str(tool/'lib'),'-L'+str(tool/'lib'),str(cp),'-o',str(cp.with_suffix('.dll'))],check=True)

if __name__=='__main__':
    build_control_dll()
    for n in [5,7,9,11]:
        graphs=build_reference(n)
        info={key:cycles(adj) for key,adj in graphs.items()}
        for mask,size,triangle,prior in [
                ([],1,False,[]),([4],1,False,[]),([8],1,False,[]),([4,8],1,False,[]),
                ([4],3,False,[]),([4],5,False,[3]),([4],6,True,[]),
                ([4],9,False,[3,5]),([4],10,True,[6])]:
            if size>n: continue
            target=set()
            for key,cs in info.items():
                if any(len(c) in mask for c in cs):continue
                if any(len(c) in prior and 0 in c for c in cs):continue
                if size!=1 and not any(0 in c and len(c)==size and
                    (not triangle or c[-1] in graphs[key][c[1]]) for c in cs):continue
                target.add(key)
            found=native_graphs(n,mask,size,triangle,prior)
            if target!=found:
                raise RuntimeError((n,mask,size,triangle,prior,len(target),len(found),len(target-found),len(found-target)))
            print(n,mask,size,triangle,prior,len(found),flush=True)
