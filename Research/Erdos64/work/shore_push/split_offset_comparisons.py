"""Search a two-pole plus a three-pole obtained by deleting a degree-two end.

The third socket gives an additional known clean turn. Only one passage per
module is allowed on a simulated physical cycle. No individual path choices
inside an unknown module are presumed to be simultaneously disjoint.
"""
import argparse
from itertools import combinations
import json


def good(graph, marks, allowed):
    n = len(graph)
    adj = [[(j,0) for j in range(n) if (edges>>j)&1] for edges in graph]
    for label,(a,b) in enumerate(marks,1):
        adj[a].append((b,label))
        adj[b].append((a,label))
    def visit(root,v,parent,prev,seen,p,turn,h):
        for w,kind in adj[v]:
            if w<root or (w==parent and kind==prev):
                continue
            if kind==1 and p or kind>=2 and turn:
                continue
            np,nt,nh = p or kind==1, max(turn,kind if kind>=2 else 0), h+int(kind==0)
            if w==root:
                if not np and not nt:
                    if nh>=4 and (nh&(nh-1))==0:
                        return False
                elif nh not in allowed[np,nt]:
                    return False
            elif not (seen>>w)&1:
                if not visit(root,w,v,kind,seen|1<<w,np,nt,nh):
                    return False
        return True
    return all(visit(v,v,-1,-1,1<<v,False,0,0) for v in range(n))


def search(n, safe_p, safe_q, mixed):
    allowed = {(True,0):safe_p, (False,2):{2}, (True,2):set()}
    for turn in (3,4):
        allowed[False,turn] = {q+1 for q in safe_q}
        allowed[True,turn] = {q+1 for q in mixed}
    graphs = 0
    for pends in ((3,4),(0,3),(2,3),(0,1),(0,2)):
        if max(pends)>=n:
            continue
        rports = (0,1,2)
        marks = [pends,(0,1),(0,2),(1,2)]
        graph = [0]*n
        need = [max(0,3-2*((v in rports)+(v in pends))) for v in range(n)]
        def extend(i):
            nonlocal graphs
            if i==n:
                graphs+=1
                if good(graph,marks,allowed):
                    return dict(pends=pends,rports=rports,edges=[(v,w) for v,w in
                                combinations(range(n),2) if graph[v]>>w&1])
                return None
            lower=max(0,need[i]-graph[i].bit_count())
            for deg in range(lower,n-i):
                for choice in combinations(range(i+1,n),deg):
                    nbrs = choice + tuple(w for w in range(i) if (graph[i]>>w)&1)
                    if any(graph[a]&graph[b]&~(1<<i) for a,b in combinations(nbrs,2)):
                        continue
                    for w in choice:
                        graph[i] |= 1<<w
                        graph[w] |= 1<<i
                    result=extend(i+1)
                    if result is not None:
                        return result
                    for w in choice:
                        graph[i] ^= 1<<w
                        graph[w] ^= 1<<i
            return None
        result=extend(0)
        if result is not None:
            return dict(n=n,graphs=graphs,witness=result)
    return dict(n=n,graphs=graphs,witness=None)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("n",nargs="+",type=int)
    p.add_argument("--p",nargs="+",default=[4,5],type=int)
    p.add_argument("--q",nargs="+",default=[2,3,4,5,6],type=int)
    p.add_argument("--mixed",nargs="+",default=[5],type=int)
    args=p.parse_args()
    for n in args.n:
        print(json.dumps(search(n,set(args.p),set(args.q),set(args.mixed))),flush=True)
