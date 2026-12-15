"""Exact bounded cycle tests on recursively substituted cubic three-poles."""
import argparse
from itertools import permutations, product

ATOMS = {
    "tetra": [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],
    "utility": [(i,j) for i in range(3) for j in range(3,6)],
    "cube": [(i,i^(1<<k)) for i in range(8) for k in range(3) if i < (i^(1<<k))],
}


def itineraries(edges):
    adj = {}
    for u,v in edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    for q in adj:
        adj[q].sort()
    ret = []
    def path(vertices):
        v = vertices[-1]
        for w in adj[v]:
            if w == vertices[0] and len(vertices) >= 3 and vertices[1]<vertices[-1]:
                turns = {}
                for i,u in enumerate(vertices):
                    left,right = vertices[i-1],vertices[(i+1)%len(vertices)]
                    unused, = set(adj[u]) - {left,right}
                    turns[u]=adj[u].index(unused)
                root = turns.pop(0,None)
                # If passing the deleted root, omit the two ambient incident edges.
                ret.append((root,len(vertices)-(2 if root is not None else 0),tuple(turns.items())))
            elif w>vertices[0] and w not in vertices:
                path(vertices+[w])
    for u in adj:
        path([u])
    return ret


def subset(a,b):
    # Each triple is considered with freely permutable external ports.
    return any(all(x & y == x for x,y in zip(a,p)) for p in permutations(b))


def closure(bound, rounds, atom_names):
    limit = (1<<(bound+1))-1
    bad = sum(1<<(1<<j) for j in range(2,bound.bit_length()) if 1<<j<=bound)
    memo = {}
    def add(a,b):
        key=(min(a,b),max(a,b))
        if key not in memo:
            c=0
            while a:
                bit=a & -a
                c|=b<<(bit.bit_length()-1)
                a-=bit
            memo[key]=c&limit
        return memo[key]
    bare = (1,1,1)
    pool = {bare}
    history={bare:("bare",())}
    for rnd in range(1,rounds+1):
        opts=sorted({p for s in pool for p in permutations(s)})
        kept=set(pool)
        visits=[0,0]
        for name in atom_names:
            traces=itineraries(ATOMS[name])
            nodes=sorted(set(v for _,_,turns in traces for v,_ in turns))
            # Complete small internal cycles early.
            order=[]
            while len(order)<len(nodes):
                def score(x):
                    assigned=set(order+[x])
                    return sum(8**(-len(set(u for u,_ in turns)-assigned)) for root,_,turns in traces if root is None)
                order.append(max((x for x in nodes if x not in order),key=score))
            grouped=[[] for _ in order]
            outer=[]
            for root,c,turns in traces:
                if root is None:
                    grouped[max(order.index(u) for u,_ in turns)].append((c,turns))
                else:
                    outer.append((root,c,turns))
            assigned={}
            def evaluate(c,turns):
                menu=1<<c
                for u,k in turns:
                    menu=add(menu,assigned[u][k])
                return menu
            def dfs(i):
                if i==len(order):
                    visits[1]+=1
                    ext=[0,0,0]
                    for root,c,turns in outer:
                        ext[root]|=evaluate(c,turns)
                    state=tuple(sorted(ext))
                    if any(subset(other,state) for other in kept):
                        return
                    kept.difference_update([other for other in kept if subset(state,other)])
                    kept.add(state)
                    history[state]=(name,tuple((u,assigned[u]) for u in nodes))
                    return
                for p in opts:
                    visits[0]+=1
                    assigned[order[i]]=p
                    if all(evaluate(c,t)&bad==0 for c,t in grouped[i]):
                        dfs(i+1)
            dfs(0)
        print(rnd, len(opts),len(kept),visits,flush=True)
        if kept==pool:
            print("fixed point",flush=True)
            break
        pool=kept
    show=lambda m:[i for i in range(bound+1) if m>>i&1]
    for s in sorted(pool):
        print([show(m) for m in s])
    return pool,history


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--bound",type=int,default=16)
    parser.add_argument("--rounds",type=int,default=10)
    parser.add_argument("atoms",nargs="*",default=list(ATOMS))
    args=parser.parse_args()
    closure(args.bound,args.rounds,args.atoms)
