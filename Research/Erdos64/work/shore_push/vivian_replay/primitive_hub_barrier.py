"""Construct a primitive cubic rim tree and verify its exact multi-visit repair."""
import json
from argparse import ArgumentParser
from pathlib import Path
from random import Random
from collections import deque

def build(r,p,girth_bound=0,seed=64,circulant=False):
    assert r>=2 and p>=4
    word=[];boundary=[];gaps=[]
    for i in range(r):
        block=[]
        for j in range(p):
            word.extend([0,1+i]);block.append(len(word)-1)
            gap=[]
            for _ in range(p):
                word.extend([0,1+r+i*p+j]);gap.append(len(word)-1)
            gaps.append(gap)
        boundary.append(block)
    n=len(word);sockets={color:[] for color in set(word)}
    for i,c in enumerate(word):sockets[c].append(i)
    distinguished=[x-1 for block in boundary for x in block[:2]]
    if circulant:
        for c,spots in list(sockets.items()):
            if c==0 or c>r:
                step=pow(5,-1,len(spots))
                sockets[c]=[spots[j*step%len(spots)] for j in range(len(spots))]
    elif girth_bound:
        rng=Random(seed)
        for c,spots in sockets.items():
            if c:
                rng.shuffle(spots)
            else:
                other=[x for x in spots if x not in distinguished];rng.shuffle(other)
                order=[]
                for i,v in enumerate(distinguished):
                    order.append(v)
                    order.extend(other[i*len(other)//len(distinguished):(i+1)*len(other)//len(distinguished)])
                sockets[0]=order
    adj=[set() for _ in range(2*n)]
    def add(a,b):
        assert a!=b and b not in adj[a]
        adj[a].add(b);adj[b].add(a)
    for i in range(n):
        add(i,(i+1)%n);add(i,n+i)
    for spots in sockets.values():
        for i,x in enumerate(spots):add(n+x,n+spots[(i+1)%len(spots)])
    assert all(len(row)==3 for row in adj)

    def avoiding_path(x,y,limit):
        todo=deque([(x,0)]);prev={x:None}
        while todo:
            v,k=todo.popleft()
            if k>=limit:continue
            for u in adj[v]:
                if u in prev or v==x and u==y:continue
                prev[u]=v
                if u==y:
                    rev=[y];back=v
                    while back is not None:rev.append(back);back=prev[back]
                    return rev[::-1]
                todo.append((u,k+1))
    switches=0
    while girth_bound:
        best=None
        for color,spots in sockets.items():
            for i,x in enumerate(spots):
                length=(best[0]-1) if best else girth_bound
                candidate=avoiding_path(n+x,n+spots[(i+1)%len(spots)],length-1)
                if candidate:best=(len(candidate),color,i)
        if not best:break
        g,c,i=best;spots=sockets[c];size=len(spots);accepted=False
        indices=list(range(size));rng.shuffle(indices)
        for j in indices:
            lo,hi=sorted([i,j])
            if hi-lo in (0,1,size-1):continue
            if c==0 and any(v in distinguished for v in spots[lo+1:hi+1]):continue
            a,b=n+spots[lo],n+spots[lo+1];x,y=n+spots[hi],n+spots[(hi+1)%size]
            if x in adj[a] or y in adj[b]:continue
            def swap(ab,cd):
                for l,u in ab:adj[l].remove(u);adj[u].remove(l)
                for l,u in cd:add(l,u)
            old=[(a,b),(x,y)];new=[(a,x),(b,y)]
            swap(old,new)
            if all(avoiding_path(l,u,g-1) is None for l,u in new):
                spots[lo+1:hi+1]=reversed(spots[lo+1:hi+1])
                accepted=True;switches+=1;break
            swap(new,old)
        if not accepted:raise RuntimeError(f'this physical layout stalled at girth {g}, p={p}, color={c}, switches={switches}')

    # A physical through-route in a child uses the forward child-rim arc.
    def rim(color,first,last):
        spots=sockets[color]
        i,j=spots.index(first),spots.index(last)
        return [n+x for x in (spots[i:j+1] if i<=j else spots[i:]+spots[:j+1])]
    changes={}
    for block in boundary:
        x,y=block[:2];w,u=x-1,y-1
        changes[w]=(y,[w]+rim(0,w,u)+list(range(u,x-1,-1))+rim(word[x],x,y)+[y])
    trace=[];i=0
    while i<n:
        if i in changes:
            last,part=changes[i];trace.extend(part);i=last+1
        else:trace.append(i);i+=1
    inject={frozenset(g[:2]) for g in gaps}
    repaired=[]
    for i,v in enumerate(trace):
        before,after=trace[i-1],trace[(i+1)%len(trace)]
        if frozenset([before,after]) in inject:
            assert v<n and word[v]==0
            choices=[rim(word[before],before,after),list(reversed(rim(word[before],after,before)))]
            repaired.extend(min(choices,key=len))
        else:repaired.append(v)
    assert len(repaired)==len(set(repaired))
    assert all(y in adj[x] for x,y in zip(repaired,repaired[1:]+repaired[:1]))
    passes={c:0 for c in sockets}
    for a,b in zip(repaired,repaired[1:]+repaired[:1]):
        if a<n<=b:passes[word[b-n]]+=1
    assert passes[0]==r and all(v==1 for c,v in passes.items() if c!=0)

    separator={x for block in boundary for x in block}|{n+x for x in sockets[0]}
    unseen=set(range(2*n))-separator;components=[]
    while unseen:
        first=unseen.pop();found={first};stack=[first]
        while stack:
            x=stack.pop()
            for y in adj[x]&unseen:
                unseen.remove(y);found.add(y);stack.append(y)
        residents=sorted({word[z-n] for z in found if z>=n})
        assert len(residents)==1
        components.append(residents[0])
    assert sorted(components)==sorted(set(word)-{0})
    assert len(components)==(p+1)*r

    # Each union omitting 0 consists of isolated physical positions; every
    # nontrivial union or complement therefore has at least p circular runs.
    assert all(word[i]==0 or (word[i-1]==0 and word[(i+1)%n]==0) for i in range(n))
    assert all(len(v)>=p for v in sockets.values())
    def cycle(k):
        def dfs(path):
            if len(path)==k:return list(path) if path[0] in adj[path[-1]] else None
            for y in adj[path[-1]]:
                if y>path[0] and y not in path:
                    found=dfs([*path,y])
                    if found:return found
        for s in range(2*n):
            found=dfs([s])
            if found:return found
    short=next((x for k in (4,8,16) if (x:=cycle(k))),None)
    return dict(labels=word,edges=[(a,b) for a in range(2*n) for b in sorted(adj[a]) if a<b],
                cap_passages=passes,repair_cycle=repaired,separator_islands=sorted(components),
                minimum_guard_visits=len(components)-r*p,physical_dyadic=short,
                certified_girth_lower_bound=girth_bound+1 if girth_bound else None,girth_switches=switches)

if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--r',type=int,default=2)
    parser.add_argument('--p',type=int,default=4);parser.add_argument('--json',type=Path)
    parser.add_argument('--girth-above',type=int,default=0);parser.add_argument('--seed',type=int,default=64)
    parser.add_argument('--circulant',action='store_true')
    args=parser.parse_args();w=build(args.r,args.p,args.girth_above,args.seed,args.circulant)
    print('r',args.r,'p',args.p,'graph order',2*len(w['labels']),'edge count',len(w['edges']),
          'compulsory islands',len(w['separator_islands']),'guard visits',w['minimum_guard_visits'],
          'repair length',len(w['repair_cycle']),'girth >=',w['certified_girth_lower_bound'],
          'switches',w['girth_switches'],'physical dyadic',w['physical_dyadic'])
    if args.json:args.json.write_text(json.dumps(w,separators=(',',':'))+'\n')
