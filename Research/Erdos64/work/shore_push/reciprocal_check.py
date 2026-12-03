"""Check the large reciprocal donor directly, including subset expansion and physical seam and mate paths."""
import argparse,json,random
from collections import defaultdict,deque
from functools import reduce
from itertools import combinations
from operator import xor
from pathlib import Path

HERE=Path(__file__).resolve().parent


def bits(mask):
    while mask:
        h=mask&-mask
        yield h.bit_length()-1
        mask^=h


def inverse(inc):
    n=len(inc)
    a=[sum(1<<i for i,c in enumerate(inc) if j in c)|(1<<(n+j)) for j in range(n)]
    for i in range(n):
        k=next(j for j in range(i,n) if a[j]>>i&1)
        a[i],a[k]=a[k],a[i]
        for j in range(n):
            if i!=j and a[j]>>i&1:a[j]^=a[i]
    return [w>>n for w in a]


def deviation(cs,forced):
    # A minimum closed-set cut: its capacity is the number of omitted columns plus the neighborhood size.
    n=len(cs);rs=sorted(set().union(*map(set,cs)))
    ren={r:i+n for i,r in enumerate(rs)}
    src=n+len(rs);sink=src+1;inf=sink+1
    cap=[defaultdict(int) for _ in range(sink+1)]
    def edge(a,b,c):cap[a][b]+=c;cap[b][a]+=0
    for i,c in enumerate(cs):
        edge(src,i,inf if i in forced else 1)
        for j in c:edge(i,ren[j],inf)
    for j in rs:edge(ren[j],sink,1)
    flow=0
    while True:
        prev={src:-1};q=deque([src])
        while q and sink not in prev:
            u=q.popleft()
            for v,w in cap[u].items():
                if w and v not in prev:prev[v]=u;q.append(v)
        if sink not in prev:return flow-n
        v=sink
        while v!=src:
            u=prev[v];cap[u][v]-=1;cap[v][u]+=1;v=u
        flow+=1


def expand(inc,labels):
    lines=defaultdict(list)
    for c in inc[3:]:
        line=tuple(sorted(labels[j] for j in c))
        assert len(set(line))==3 and reduce(xor,line)==0
        lines[line].append(c)
    cuts=0;minimum=None
    for cs in lines.values():
        for i,j in combinations(range(len(cs)),2):
            if set(cs[i]).isdisjoint(cs[j]):continue
            d=deviation(cs,[i,j]);cuts+=1
            minimum=d if minimum is None else min(minimum,d)
    return cuts,minimum


def bfs(adj,u,v,avoid=(),del_edge=None,rng=None):
    pred={u:-1};q=deque([u])
    while q:
        a=q.popleft()
        ns=sorted(adj[a])
        if rng:rng.shuffle(ns)
        for b in ns:
            if b in pred or b in avoid or (a,b)==del_edge or (b,a)==del_edge:continue
            pred[b]=a
            if b==v:
                p=[v]
                while p[-1]!=u:p.append(pred[p[-1]])
                return p[::-1]
            q.append(b)
    return None


def four_demands(adj,m):
    pairs=[(0,1),(m,m+1),(2,m+2),(2,m+2)]
    rng=random.Random(64033)
    for _ in range(500):
        rem=[set(ns) for ns in adj]
        order=list(range(4));rng.shuffle(order);ans=[None]*4
        for i in order:
            ans[i]=bfs(rem,*pairs[i],rng=rng)
            if ans[i] is None:break
            for a,b in zip(ans[i],ans[i][1:]):rem[a].remove(b);rem[b].remove(a)
        if all(ans):return ans


def distances(adj,t):
    ds={t:0};q=deque([t])
    while q:
        v=q.popleft()
        for w in adj[v]:
            if w not in ds:ds[w]=ds[v]+1;q.append(w)
    return ds


def exact_paths(adj,start,end,k,forbidden,dist):
    p=[start];seen=set(forbidden)|{start}
    def search(a,t):
        if a==end:
            if t==0:yield p[:]
            return
        if t<dist[a] or (t-dist[a])%2:return
        for w in sorted(adj[a],key=dist.get):
            if w not in seen:
                seen.add(w);p.append(w)
                yield from search(w,t-1)
                p.pop();seen.remove(w)
    yield from search(start,k)


def two_mate_cycle(adj,m,k):
    s,t=0,1
    for u,v in [(m,m+1),(m+1,m)]:
        du,dv=distances(adj,u),distances(adj,v)
        for l in range(du[s],k-1-dv[t],2):
            for p in exact_paths(adj,s,u,l,{t,v},du):
                q=next(exact_paths(adj,t,v,k-2-l,set(p),dv),None)
                if q:return p+q[::-1]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path)
    args=ap.parse_args()
    data=json.loads(args.input.read_text());cols=data['cols'];m=len(cols)
    rows=[[i for i,c in enumerate(cols) if j in c] for j in range(m)]
    out={}
    for key,inc in [('ylabels',cols),('xlabels',rows)]:
        labs=data[key]
        assert [len(c) for c in inc]==[2]*3+[3]*(m-3)
        assert all(len(set(c))==len(c) for c in inc)
        inv=inverse(inc)
        assert labs==[sum(((inv[i]>>j)&1)<<i for i in range(3)) for j in range(m)]
        assert labs[:3]==[3,3,4] and labs.count(3)==2 and len(set(labs))==7
        assert [tuple(sorted(labs[j] for j in c)) for c in inc[:2]]==[(4,5),(4,6)]
        for a,b in [(0,1),(1,0)]:
            assert all(not(inv[i]>>a&1) for i,c in enumerate(inc) if b in c)
        counts,delta=expand(inc,labs)
        out[key]={'single_line_pair_cuts':counts,'least_tested_surplus':delta}
        assert delta>=3
    B=[set(m+j for j in col) for col in cols]+list(map(set,rows))
    P=[ns.copy() for ns in B]
    for a,b in [(0,1),(m,m+1)]:P[a].add(b);P[b].add(a)
    girth=min((p for a in range(2*m) for b in P[a] if a<b and
               (p:=bfs(P,a,b,del_edge=(a,b)))),key=len)
    out['girth']=len(girth);out['shortest_cycle']=girth
    assert len(girth)>=data.get('forbidden_below',3)
    paths=four_demands(B,m)
    assert paths
    out['cut_witness']=paths
    for k in (4,8,16,32,64):
        C=two_mate_cycle(B,m,k)
        if C:
            assert len(set(C))==len(C)==k and all(b in P[a] for a,b in zip(C,C[1:]+C[:1]))
            assert sum((a<m)==(b<m) for a,b in zip(C,C[1:]+C[:1]))==2
            out['two_mate_cycle']=C;break
    dest=args.input.with_name(args.input.stem+'_check.json')
    dest.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('order',2*m,'girth',len(girth),'two-mate cycle',len(out.get('two_mate_cycle',[])),
          'regular expansion',out['ylabels'],out['xlabels'],'local cut paths',list(map(len,paths)))


if __name__=='__main__':main()
