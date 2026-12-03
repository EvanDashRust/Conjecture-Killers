"""Can a square-free cubic core retain the hard crossing cut in a cyclic
three-sheet cover of its actual 40-vertex substrate? Face voltages must all
be nonzero. In the tree gauge they and one winding voltage specify the cover.
First test finite *open* windows for short physical crossing dyadics. Only
if a window-free pattern remains is an entire cylindrical cover inspected.
"""
from itertools import product
from collections import Counter
import json
from prisms import HERE


def model(cols,flux,wind=0,closed=False,p=3):
    k=len(cols)
    adj={}
    def add(a,b):
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    for i,(r,a,b) in enumerate(cols):
        for s in range(p):
            def route(u,v,w,j):
                seq=[u,*[(i,j,s,h) for h in range(1,w)],v]
                for x,y in zip(seq,seq[1:]):add(x,y)
            route((i,0,s),(i,1,s),r,2)
            if i+1<k or closed:
                j=(i+1)%k
                seam=wind if j==0 else 0
                route((i,0,s),(j,0,(s+seam)%p),a,3)
                route((i,1,s),(j,1,(s+seam+flux[i])%p),b,4)
    labels=sorted(adj)
    ix={v:i for i,v in enumerate(labels)}
    return [[ix[u] for u in sorted(adj[v])] for v in labels],labels


def find(adj,lengths):
    limit=max(lengths)
    for root,row in enumerate(adj):
        used=1<<root
        def dfs(v,seen,path):
            if len(path) in lengths and root in adj[v] and path[1]<v:
                return path
            if len(path)==limit:return None
            for w in adj[v]:
                if w>root and not seen>>w&1:
                    res=dfs(w,seen|1<<w,path+[w])
                    if res:return res
            return None
        result=dfs(root,used,[root])
        if result:return result
    return None


def main():
    base=json.loads((HERE/'completion_results.json').read_text())[-1]['result']['shape']
    cols=list(map(tuple,base['seed']))*2
    k=len(cols)
    allowed=set(product((1,2),repeat=k))
    tests=[]
    for span in range(2,7):
        if not allowed:break
        for j in range(len(base['seed'])):
            patterns=sorted({tuple(f[(j+a)%k] for a in range(span-1)) for f in allowed})
            good=set()
            for v in patterns:
                cs=[cols[(j+a)%k] for a in range(span)]
                adj,names=model(cs,v)
                w=find(adj,{4,8,16})
                if w:
                    tests.append(dict(start=j,cols=cs,flux=v,cycle=[names[i] for i in w]))
                else:good.add(v)
            for offset in (j,j+len(base['seed'])):
                allowed={f for f in allowed if tuple(f[(offset+a)%k] for a in range(span-1)) in good}
        print('window',span,'surviving face words',len(allowed),flush=True)
    full=[]
    for f in sorted(allowed):
        for t in range(3):
            adj,names=model(cols,f,t,True)
            w=find(adj,{4,8,16})
            full.append(dict(flux=f,wind=t,cycle=[names[i] for i in w] if w else None))
    print('full cases',len(full),'still lack C4/8/16',sum(not x['cycle'] for x in full),flush=True)
    (HERE/'ternary_lift.json').write_text(json.dumps(dict(windows=tests,global_cases=full,
            face_patterns=2**k,voltage_assignments=3*(2**k)),separators=(',',':'))+'\n')


if __name__=='__main__':main()
