"""Join the four minimum C4,C8-free one-deficit cubic graphs in all ten ways."""
from pathlib import Path
from itertools import combinations_with_replacement
from ast import literal_eval
import json
import os
from parity_search import check_graph, graph6
from simple_core import solve

here=Path(__file__).resolve().parent
root=here.parent/"structural"/"2026-11-28_root_min48_classes.txt"
out=here/"bridge_simple"
out.mkdir(exist_ok=True)
cadical=Path(os.environ["USERPROFILE"])/".elan/toolchains/leanprover--lean4---v4.33.1/bin/cadical.exe"

def encode(adj):
    n=len(adj)
    assert n<63
    seq=[(adj[j]>>i)&1 for j in range(n) for i in range(j)]
    seq.extend([0]*(-len(seq)%6))
    packed=[sum(bit<<(5-k) for k,bit in enumerate(seq[i:i+6])) for i in range(0,len(seq),6)]
    return "".join(chr(i+63) for i in [n,*packed])

def blocks():
    for line in root.read_text().splitlines():
        if line.startswith("(("):
            yield literal_eval(line.split(" [")[0])

def join(left,right):
    adj=[0]*46
    roots=[]
    for shift,edges in ((0,left),(23,right)):
        for a,b in edges:
            a,b=a+shift,b+shift
            adj[a]|=1<<b
            adj[b]|=1<<a
        deficit,=[v for v in range(shift,shift+23) if adj[v].bit_count()==2]
        roots.append(deficit)
    a,b=roots
    adj[a]|=1<<b
    adj[b]|=1<<a
    check_graph(adj)
    return adj

if __name__=="__main__":
    parts=list(blocks())
    assert len(parts)==4
    for i,j in combinations_with_replacement(range(4),2):
        adj=join(parts[i],parts[j])
        graph=encode(adj)
        assert graph6(graph)==adj
        (out/f"g{i}{j}.g6").write_text(graph)
        for t in (2,4,8):
            case=out/f"g{i}{j}_t{t}"
            result=solve(adj,t,cadical,case,40)
            print(i,j,t,result["result"],len(result.get("blocked_obstructions",[])),flush=True)
