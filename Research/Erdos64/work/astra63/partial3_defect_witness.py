"""Construct the true graph behind a feasible two-defect signature and check its cycles."""
from pathlib import Path
from itertools import permutations
import json
import separator3_physical as f
from atom_width import width3
from collections import deque

def oriented(rep,source,target):
    for p in permutations(range(3)):
        if f.relabel(source,p)==target:return f.dressed(rep,p)
    raise ValueError((source,target))
def save(state,hit,seeds,history,D):
    reps={}
    for r in json.loads(Path("separator3_physical_states.json").read_text()):
        s=tuple(r["degree"]),tuple(r["masks"])
        rep=r["size"],r["edges"]
        for p in permutations(range(3)):
            reps[f.relabel(s,p)]=f.dressed(rep,p)
    slots=((1,2,3),(0,2,3),(0,1,3))
    def exact(rep):
        if D==16:return f.signature(*rep,check=False)
        was=f.B
        try:
            f.B=D
            return f.signature(*rep,check=False)
        finally:
            f.B=was
    def build(s):
        if s in reps:return reps[s]
        if s in seeds:
            ps,kids,E=seeds[s]
            rep=f.construct([reps[t] for t in kids],ps,E,True)
        else:
            prev,ori,same,data=history[s]
            child=oriented(build(prev),prev,ori)
            if same:
                _,s2=data
                rep=f.construct([child,reps[s2]],((0,1,2),)*2,(),False)
            else:
                kids,E=data
                rep=f.construct([child]+[reps[t] for t in kids],slots[:len(kids)+1],E,True)
        return oriented(rep,exact(rep),s)
    d,m,E=hit
    n,edges=oriented(build(state),state,(d,m))
    edges=list(edges)+list(E)
    A=[set() for _ in range(n)]
    for u,v in edges:
        assert u!=v and v not in A[u]
        A[u].add(v);A[v].add(u)
    terminals=[i for i,x in enumerate(A) if len(x)==2]
    assert len(terminals)==2 and min(map(len,A))==2
    assert width3(tuple(sum(1<<u for u in nb) for nb in A))
    s,t=terminals
    queue=deque([s]);dist={s:0}
    while queue:
        v=queue.popleft()
        for w in A[v]:
            if w not in dist:dist[w]=dist[v]+1;queue.append(w)
    assert len(dist)==n
    def witness(d):
        def find(v,used,path):
            if len(path)==d:
                return tuple(path) if start in A[v] else None
            for w in A[v]:
                if w>start and not(used>>w&1):
                    ans=find(w,used|(1<<w),path+[w])
                    if ans:return ans
        for start in range(n):
            ans=find(start,1<<start,[start])
            if ans:return ans
    dy={}
    for length in [4,8,16,32,64,128]:
        if length>n:break
        if length>D and dy:break
        c=witness(length)
        if c:dy[length]=c
        if c is None and length>D:print("extra exact negative",length,flush=True)
    filename="partial3_two_defect_"+str(D)+".json"
    body={"vertices":n,"edges":edges,"terminals":terminals,"distance":dist[t],"dyadic_witnesses":dy}
    Path(filename).write_text(json.dumps(body,separators=(",",":"))+"\n")
    print("physical two-defect",n,len(edges),"distance",dist[t],"dyadics found",list(dy),filename,flush=True)
