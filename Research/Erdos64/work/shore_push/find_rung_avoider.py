"""Exact prefix pruning for permutations with no dyadic two- or four-rung cycle."""
from itertools import combinations
from indexed_four_rung import DiamondIndex, literal, physical
from collections import deque
from pathlib import Path
import argparse
import json

def power(k):
    return k>=4 and k&(k-1)==0

def extendable(prefix,y):
    x=len(prefix)
    for i,u in enumerate(prefix):
        if power(x-i+abs(y-u)+2):
            return False
    for i,j,k in combinations(range(x),3):
        a,b=sorted((prefix[i],prefix[j]))
        c,d=sorted((prefix[k],y))
        if a<d and c<b and power(4+j-i+x-k+abs(a-c)+abs(b-d)):
            return False
    return True

def find(n):
    nodes=0
    def search(p,remain):
        nonlocal nodes
        nodes+=1
        if not remain: return list(p)
        for y in sorted(remain):
            if (not p and y==0) or (len(remain)==1 and y==n-1): continue
            if extendable(p,y):
                r=search(p+[y],remain-{y})
                if r is not None: return r
    return search([],set(range(n))),nodes

def full_shore(pi):
    n=len(pi)
    adj=[set() for _ in range(2*n)]
    def edge(x,y):
        assert x!=y and y not in adj[x]
        adj[x].add(y); adj[y].add(x)
    for i in range(n-1):
        edge(i,i+1); edge(n+i,n+i+1)
    for i,j in enumerate(pi): edge(i,n+j)
    edge(n-1,2*n-1)
    assert [len(r) for r in adj]==[2]+[3]*(n-1)+[2]+[3]*(n-1) and n not in adj[0]
    queue=deque([0]); dist={0:0}
    while queue:
        x=queue.popleft()
        for y in adj[x]:
            if y not in dist: dist[y]=dist[x]+1; queue.append(y)
    cycles={}
    def walk(p,s):
        for y in adj[p[-1]]:
            if y==p[0] and power(len(p)):
                cycles.setdefault(len(p),p[:])
            if y>p[0] and y not in s:
                walk(p+[y],s|{y})
    for i in range(2*n): walk([i],{i})
    return dict(pi=pi,edges=[[x,y] for x in range(2*n) for y in sorted(adj[x]) if x<y],
                distance=dist[n],longest=2*n-1,full_shore_dyadics=cycles)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('max_n',type=int)
    args=parser.parse_args()
    for n in range(3,args.max_n+1):
        p,nodes=find(n)
        print(n,p,nodes,flush=True)
        if p:
            index=DiamondIndex(p)
            for k in range(2,(2*n).bit_length()):
                assert next(index.cycles(2**k),None) is None
            if n<=14:
                data=full_shore(p)
                print('shore dyadics',list(data['full_shore_dyadics']),'d,b',data['distance'],data['longest'],flush=True)
                path=Path(__file__).with_name('four_rung_avoider_'+str(n)+'.json')
                path.write_text(json.dumps(data,separators=(',',':'))+'\n')
