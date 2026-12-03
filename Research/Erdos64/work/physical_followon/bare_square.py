"""Residual four-cycle with one bare branch, three triangle rings and deviation sum one."""
from itertools import permutations, product,combinations
from collections import Counter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def witness(adj,length,pins):
    def step(path,seen,used):
        if len(path)==length:
            e=tuple(sorted((path[-1],path[0])))
            if path[0] in adj[path[-1]] and used+(e in pins)<=2:return path
            return
        for w in adj[path[-1]]:
            if w>path[0] and w not in seen:
                count=used+(tuple(sorted((path[-1],w))) in pins)
                if count<=2:
                    hit=step(path+[w],seen|{w},count)
                    if hit:return hit
    for v in range(len(adj)):
        hit=step([v],{v},0)
        if hit:return hit


def main():
    h=Counter();loss=[]
    for S in sorted(set(permutations([2,3,3]))):
        choices=[]
        for s in S:
            third=[]
            for t in range(1,6):
                if t==s:continue
                corners=sorted((0,s,t))
                gaps=sorted(((corners[(i+1)%3]-corners[i])%6) for i in range(3))
                if gaps in ([1,2,3],[2,2,2]):third.append(t)
            choices.append(third)
        for tips in product(*choices):
            T=[(6*i+j,6*i+(j+1)%6) for i in range(3) for j in range(6)]
            T += [(18,0),(S[0],6),(6+S[1],12),(12+S[2],18)]
            col=[None]*19;col[18]=0
            for _ in range(19):
                for x,y in T:
                    if col[x]!=None:col[y]=1-col[x]
                    if col[y]!=None:col[x]=1-col[y]
            assert all(col[x]!=col[y] for x,y in T)
            marks=[[6*i+j for j in range(6) if j not in (0,S[i],tips[i])] for i in range(3)]
            bonds=[[(x,y) for x,y in product(marks[i],marks[j]) if col[x]==col[y]]
                   for i,j in ((0,1),(1,2),(0,2))]
            for M in product(*bonds):
                if len(set(sum((list(e) for e in M),[])))<6:continue
                adj=[set() for _ in col]
                for x,y in T+list(M):adj[x].add(y);adj[y].add(x)
                h['layouts']+=1
                hit=witness(adj,16,set(M))
                if not hit:
                    h['no_16']+=1
                    if not any(witness(adj,k,set(M)) for k in (4,8)):
                        h['no_dyadic']+=1
                        loss.append([S,tips,M])
    print(h)
    (HERE/'bare_square.json').write_text(json.dumps(dict(count=h,unresolved=loss),separators=(',',':'))+'\n')
if __name__=='__main__':main()
