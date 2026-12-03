"""All flat foldings of a hexagonal disk, including orientation reversal."""
from collections import Counter, deque
from itertools import combinations, permutations
import argparse
from rotating_hex import face, patch


PERMS = list(permutations(range(3)))
COMP = [[PERMS.index(tuple(p[q[i]] for i in range(3))) for q in PERMS] for p in PERMS]
INV = [next(j for j in range(6) if COMP[i][j] == 0) for i in range(6)]


def disk(radius):
    fs = {(i,j) for i in range(-radius,radius+1) for j in range(-radius,radius+1)
          if abs(i+j) <= radius}
    edges = patch(fs)
    sites = sorted(edges)
    ids = {s:i for i,s in enumerate(sites)}
    return ([tuple(ids.get(edges[v].get(c),-1) for c in range(3)) for v in sites],
            [s[0] for s in sites], [[ids[w] for w in face(*f)] for f in sorted(fs)])


def merge(graph,state,u,v,p):
    root,tag = map(list,state)
    queue = [(u,v,p)]
    while queue:
        u,v,p = queue.pop()
        a,b = root[u],root[v]
        # A tag takes original slots to those at the class representative.
        m = COMP[tag[v]][COMP[p][INV[tag[u]]]]
        if a==b:
            if m != 0:
                return None
            continue
        if a < b:
            a,b,m = b,a,INV[m]
        left = [i for i,r in enumerate(root) if r==a]
        right = [i for i,r in enumerate(root) if r==b]
        for i in left:
            root[i], tag[i] = b,COMP[m][tag[i]]
        for i in left:
            for j in right:
                q = COMP[INV[tag[j]]][tag[i]]
                for c,c1 in enumerate(PERMS[q]):
                    x,y = graph[i][c],graph[j][c1]
                    if x>=0 and y>=0:
                        queue.append((x,y,q))
    return tuple(root),tuple(tag)


def projection(graph,state):
    root,tag = state
    slots = {v:{} for v in root}
    for i,row in enumerate(graph):
        dst = slots[root[i]]
        for c,j in enumerate(row):
            if j != -1:
                k = PERMS[tag[i]][c]
                assert dst.setdefault(k,root[j]) == root[j]
    if any(v in row.values() or len(set(row.values())) != len(row) for v,row in slots.items()):
        return None
    return {v:set(row.values()) for v,row in slots.items()}


def small_cycle(adj):
    for k in (4,8,16):
        if k > len(adj):
            break
        for start in sorted(adj):
            path=[start]
            def visit(v,seen):
                if len(path)==k:
                    return tuple(path) if start in adj[v] else None
                for w in adj[v]:
                    if w>start and w not in seen:
                        path.append(w)
                        r=visit(w,seen|{w})
                        if r:return r
                        path.pop()
                return None
            r=visit(start,{start})
            if r:return r
    return None


def verify(radius,bipartite=True,oriented=False,simple_faces=False):
    graph,colors,faces=disk(radius)
    begin=(tuple(range(len(graph))),tuple(0 for _ in graph))
    todo=deque([begin]); seen={begin};counts=Counter()
    while todo:
        state=todo.popleft()
        if simple_faces and any(len({state[0][i] for i in f})<6 for f in faces):
            counts['pinched face']+=1
            continue
        adj=projection(graph,state)
        if adj is None:
            counts['nonsimple']+=1
            continue
        cycle=small_cycle(adj)
        if cycle is None:
            print('surviving quotient',len(adj),state,dict(counts),flush=True)
            return False
        counts[len(cycle)]+=1
        for u,v in combinations(cycle,2):
            if bipartite and colors[u]!=colors[v]:continue
            for p in range(6):
                if oriented and PERMS[p] not in ((0,1,2),(1,2,0),(2,0,1)):
                    continue
                child=merge(graph,state,u,v,p)
                if child is not None and child not in seen:
                    seen.add(child);todo.append(child)
    print('all foldings covered',radius,len(graph),len(seen),dict(counts),flush=True)
    return True


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('radius',type=int,nargs='?',default=1)
    arg.add_argument('--any-target',action='store_true')
    arg.add_argument('--oriented',action='store_true')
    arg.add_argument('--simple-faces',action='store_true')
    args=arg.parse_args()
    verify(args.radius,not args.any_target,args.oriented,args.simple_faces)
