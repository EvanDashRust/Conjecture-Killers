"""Reconstruct an actual graph from a pole-language derivation. Uses only stdlib."""
import argparse
import itertools
import json
from pathlib import Path
from three_cut_language import ATOMS, closure

def counted(edges,ports,bound):
    # Independent DFS; at each pair the unused port is allowed as an interior vertex.
    adj={}
    for a,b in edges:
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    def lengths(s,t):
        found=set()
        def visit(a,used):
            if a==t:
                found.add(len(used)-1)
                return
            if len(used)<=bound:
                for b in adj[a]-used:
                    visit(b,used|{b})
        visit(s,{s})
        return sum(1<<n for n in found)
    return tuple(lengths(ports[(i+1)%3],ports[(i+2)%3]) for i in range(3))

def build(state,history,bound):
    key=tuple(sorted(state))
    name,choices=history[key]
    if name=="bare":
        return [],(0,0,0),1
    E=ATOMS[name]
    nbr={v:sorted(b if a==v else a for a,b in E if v in (a,b)) for v in {a for e in E for a in e}}
    edges=[]
    external={}
    n=0
    for u,child in choices:
        inside,ports,nn=build(child,history,bound)
        edges.extend((a+n,b+n) for a,b in inside)
        external[u]={v:n+p for v,p in zip(nbr[u],ports)}
        n+=nn
    for u,v in E:
        if u and v:
            edges.append((external[u][v],external[v][u]))
    attach=[external[u][0] for u in nbr[0]]
    real=counted(edges,attach,bound)
    perm=next(p for p in itertools.permutations(range(3)) if tuple(real[i] for i in p)==state)
    return edges,tuple(attach[i] for i in perm),n

def check_cycles(n,edges,bound):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(a)==3 for a in adj)
    spectrum={}
    def walk(s,v,used,path):
        if len(path)>=3 and s in adj[v] and path[1]<v:
            spectrum.setdefault(len(path),path[:])
        if len(path)<bound:
            for w in adj[v]-used:
                if w>s:
                    walk(s,w,used|{w},path+[w])
    for s in range(n):
        walk(s,s,{s},[s])
    return spectrum

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    bound=16
    for rounds in range(2,8):
        pool,history=closure(bound,rounds,["tetra"])
        block=next((s for s in sorted(pool) if all(m&sum(1<<(i-2) for i in (4,8,16))==0 for m in s) and s!=(1,1,1)),None)
        if block is None:
            continue
        edges,ports,n=build(block,history,bound)
        edges.extend((n,p) for p in ports)
        spec=check_cycles(n+1,edges,bound)
        assert not set(spec)&{4,8,16}
        print("cubic order",n+1,"size",len(edges),"all lengths through",bound,sorted(spec))
        if args.output:
            args.output.write_text(json.dumps({"n":n+1,"edges":edges,"short_cycle_witnesses":spec},indent=1)+"\n")
        break
