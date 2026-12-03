"""Join two rooted 23-vertex extremal blocks after opening one vertex apiece.

Remove the unique degree-two vertex on each side and join their two
exposed neighbors by one of the two perfect matchings. Verify the absence
of 4- and 8-cycles and explore all possible simple dyadic core scales.
"""
from itertools import combinations_with_replacement
from bridge_tests import blocks,encode,here,cadical
from parity_search import bits,check_graph
from simple_core import solve

def two_sum(left,right,reverse):
    adj=[0]*44
    ports=[]
    for shift,edges in [(0,left),(22,right)]:
        incident=[0]*23
        for a,b in edges:
            incident[a]+=1
            incident[b]+=1
        root,=[r for r,k in enumerate(incident) if k==2]
        port=[]
        label=lambda v: shift+v-(v>root)
        for a,b in edges:
            if root in (a,b):
                port.append(label(b if a==root else a))
            else:
                u,v=label(a),label(b)
                adj[u]|=1<<v
                adj[v]|=1<<u
        ports.append(port)
    if reverse: ports[1].reverse()
    for a,b in zip(*ports):
        adj[a]|=1<<b
        adj[b]|=1<<a
    check_graph(adj)
    return adj

def cycle(adj,length):
    def extend(start,path,mask):
        if len(path)==length:
            return path if adj[path[-1]]>>start&1 else None
        for v in bits(adj[path[-1]]&~mask):
            if v>start:
                p=extend(start,path+[v],mask|(1<<v))
                if p:return p
        return None
    for v in range(len(adj)):
        p=extend(v,[v],1<<v)
        if p:return p
    return None

if __name__=="__main__":
    parts=list(blocks())
    out=here/"two_cut_simple"
    out.mkdir(exist_ok=True)
    for i,j in combinations_with_replacement(range(4),2):
        for reverse in (0,1):
            adj=two_sum(parts[i],parts[j],reverse)
            name=f"g{i}{j}r{reverse}"
            (out/(name+".g6")).write_text(encode(adj))
            if any(cycle(adj,t) for t in (4,8)):
                print(name,"has C4/C8",flush=True)
                continue
            for t in [2,4]:
                result=solve(adj,t,cadical,out/(name+f"_t{t}"),50)
                print(name,t,result["result"],flush=True)
