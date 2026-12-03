"""Test every deterministic labeled folding of a finite patch of the hexagonal lattice."""
from collections import Counter,defaultdict
from itertools import combinations,product
import argparse,json
from pathlib import Path


def chart(w,h):
    edge=[]
    for i,j in product(range(w),range(h)):
        for label,(di,dj) in enumerate(((0,0),(1,0),(0,1))):
            edge.append(((0,i,j),(1,i+di,j+dj),label))
    nodes=sorted({v for a,b,c in edge for v in (a,b)})
    return nodes,[(nodes.index(a),nodes.index(b),c) for a,b,c in edge]


def theta_chart():
    # Four hexagonal faces. Keep their perimeter and the indicated interior chord.
    edges=Counter()
    for i,j in ((0,0),(1,0),(0,1),(0,2)):
        p=[(0,i,j),(1,i+1,j),(0,i+1,j),(1,i+1,j+1),(0,i,j+1),(1,i,j+1)]
        for a,b in zip(p,p[1:]+p[:1]):
            edges[tuple(sorted((a,b)))]+=1
    use=[e for e,v in edges.items() if v==1]+[((0,0,2),(1,1,2))]
    nodes=sorted({v for e in use for v in e})
    def index(e):
        a,b=e
        return nodes.index(a),nodes.index(b),((0,0),(1,0),(0,1)).index((b[1]-a[1],b[2]-a[2]))
    return nodes,[index(e) for e in sorted(use)]


def fold(part,edges,merge):
    parent=list(part)
    def top(v):
        while parent[v]!=v:
            v=parent[v]
        return v
    def union(u,v):
        x,y=top(u),top(v)
        if x==y:return False
        parent[max(x,y)]=min(x,y)
        return True
    union(*merge)
    while True:
        ends={}
        change=False
        for a,b,c in edges:
            for u,v in ((a,b),(b,a)):
                key=top(u),c
                if key in ends:
                    change=union(ends[key],v) or change
                else:ends[key]=v
        if not change:return tuple(top(i) for i in range(len(part)))


def dyadic(edges,part,nodes):
    adj=defaultdict(dict)
    for a,b,c in edges:
        a,b=part[a],part[b]
        adj[a][c]=b
        adj[b][c]=a
    for length in (2,4,8,16):
        for root in sorted(adj):
            path=[root]
            labels=[]
            def visit(v,seen):
                for c,w in adj[v].items():
                    if labels and c==labels[-1]:continue
                    if len(path)==length:
                        if w==root and c>labels[0]:
                            return (path.copy(),labels+[c])
                    elif w>root and not seen>>w&1:
                        path.append(w)
                        labels.append(c)
                        hit=visit(w,seen|1<<w)
                        if hit:return hit
                        path.pop()
                        labels.pop()
            hit=visit(root,1<<root)
            if hit:return hit


def verify(w,h,save=False,theta=False):
    nodes,edges=theta_chart() if theta else chart(w,h)
    root=tuple(range(len(nodes)))
    queue=[root]
    memo={}
    while queue:
        part=queue.pop()
        if part in memo:continue
        hit=dyadic(edges,part,nodes)
        if not hit:
            print('open folding',w,h,'states',len(memo),'classes',len(set(part)))
            return False
        path,labels=hit
        children=set()
        for a,b in combinations(path,2):
            if nodes[a][0]!=nodes[b][0]:continue
            t=fold(part,edges,(a,b))
            assert len(set(t))<len(set(part))
            children.add(t)
        memo[part]=(path,labels,children)
        queue.extend(sorted(children))
    print('proved',w,h,'states',len(memo),Counter(len(p) for p,l,c in memo.values()))
    if save:
        ordered=sorted(memo)
        index={p:i for i,p in enumerate(ordered)}
        output=[(p,memo[p][0],memo[p][1],sorted(index[t] for t in memo[p][2])) for p in ordered]
        obj={'width':w,'height':h,'theta':theta,'root':index[root],'nodes':output}
        Path(__file__).with_suffix('.json').write_text(json.dumps(obj,separators=(',',':'))+'\n')
    return True


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('w',type=int)
    p.add_argument('h',type=int)
    p.add_argument('--save',action='store_true')
    p.add_argument('--theta',action='store_true')
    args=p.parse_args()
    verify(args.w,args.h,args.save,args.theta)
