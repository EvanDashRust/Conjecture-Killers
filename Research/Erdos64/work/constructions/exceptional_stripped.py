"""Find two-terminal pieces beyond the unexceptional treewidth-four closure."""
from collections import deque,Counter
from itertools import combinations,permutations
from time import perf_counter
import json,sys
import native_tree
import heapq
from native_tree import Algebra,HERE,search
from tree_concrete import reorder,join
from fold import find_cycles


def run(target,cubic,cap,seconds):
    n=5;alg=Algebra(n,target,True);lib=native_tree.lib;orders=list(permutations(range(n)))
    plain,factors,ordinary=search(n,target,cubic,cap,seconds,1000,alg,True)
    exceptional={};nodes=[];isfactor=set();queue=deque(); start=perf_counter()
    def add(s,origin,factor):
        if s is None:return
        if s not in exceptional:exceptional[s]=origin;nodes.append(s)
        if factor and s not in isfactor:isfactor.add(s);queue.append(s)
    def forget(stage,s,x,degree):
        ds=alg.degrees(s)
        ns=[j for j in range(n) if j!=x and (not cubic or ds[j]<3)]
        lo=degree-ds[x]
        if degree==2 and lo<0:return
        lo=max(0,lo)
        hi=min(len(ns),lo) if cubic or degree==2 else len(ns)
        for k in range(lo,hi+1):
            for star in combinations(ns,k):
                add(alg.factor(s,x,star,cubic),('forget',stage,s,x,star),True)
    def merge(s,t):
        if cubic and sum(alg.degrees(s))+sum(alg.degrees(t))>3*n:return
        for u in alg.attach(s,t,cubic):add(u,('join',1,s,t),False)
    def build(stage,s):
        op=(ordinary,exceptional)[stage][s]
        if op[0]=='empty':return [set() for _ in range(n)]
        if op[0]=='forget':
            _,prev,p,x,star=op;g=build(prev,p)
            for v in star:g[x].add(v);g[v].add(x)
            perm=lib.factor_order(p,alg.star(x,star),x,int(cubic),alg.output)
            assert alg.output.raw==s
            slots=list(range(n));slots[x]=len(g)
            return reorder(reorder(g+[set()],slots),orders[perm])
        _,stage,left,right=op
        pq=lib.join_witness(left,right,s,int(cubic));assert pq>=0;p,q=divmod(pq,1000)
        return reorder(join(build(stage,left),reorder(build(0,right),orders[p]),n,cubic),orders[q])
    def finish(s):
        g=build(1,s);vlist=[i for i,row in enumerate(g)if row];ids={v:i for i,v in enumerate(vlist)}
        g=[set(ids[w]for w in g[v])for v in vlist]
        deficiencies=[v for v,row in enumerate(g) if len(row)<3]
        print('order',len(g),'degrees',dict(Counter(map(len,g))),'deficient',deficiencies,flush=True)
        path=HERE/f'two_port_tw4_no{target}_{"cubic" if cubic else "all"}.json'
        path.write_text(json.dumps([sorted(r)for r in g]),encoding='utf8')
        for d in [4,8,16,32,64,128]:
            if d>len(g):break
            cycle=next(find_cycles(g,d,1),None);print('cycle',d,cycle,flush=True)
            if d<=target:assert cycle is None
            elif cycle:break
    for s in plain:
        for x in range(n):forget(0,s,x,2)
    print('seeds',len(nodes),flush=True)
    if '--linear' in sys.argv:
        inspected=set();heap=[];serial=0;count=0
        def inspect(s):
            if s in inspected:return False
            inspected.add(s)
            if sum(d in (1,2)for d in alg.degrees(s))<=1:
                print('COMPLETABLE',count,len(inspected),flush=True);finish(s);return True
            for x in range(n):forget(1,s,x,3)
            return False
        while queue or heap:
            while queue:
                s=queue.popleft();ds=alg.degrees(s)
                rank=(sum(d in (1,2)for d in ds),sum(max(0,3-d)for d in ds if d))
                heapq.heappush(heap,(rank,serial,s));serial+=1
            _,_,f=heapq.heappop(heap);count+=1
            if inspect(f):return
            for other in plain[1:]:
                if cubic and sum(alg.degrees(f))+sum(alg.degrees(other))>3*n:continue
                for s in alg.attach(f,other,cubic):
                    add(s,('join',1,f,other),False)
                    if inspect(s):return
            if count%100==0:
                print(count,len(inspected),len(isfactor),round(perf_counter()-start,2),flush=True)
            if len(nodes)>cap or perf_counter()-start>seconds:
                print('BUDGET LIMITED',count,len(inspected),len(isfactor),flush=True);return
        print('EXHAUSTED LINEAR',count,len(inspected),len(isfactor),flush=True);return
    for i,s in enumerate(nodes):
        if sum(d in (1,2)for d in alg.degrees(s))<=1:
            print('COMPLETABLE',i,len(nodes),flush=True);finish(s);return
        for x in range(n):forget(1,s,x,3)
        for t in factors:merge(s,t)
        while queue:
            f=queue.popleft()
            # The exceptional factor attaches to any ordinary partial graph.
            for other in plain[1:]:merge(f,other)
            if len(nodes)>cap or perf_counter()-start>seconds:
                print('BUDGET LIMITED',i,len(nodes),len(isfactor),flush=True);return
        if i%200==0:
            print(i,len(nodes),len(isfactor),round(perf_counter()-start,2),flush=True)
    print('EXHAUSTED',len(nodes),len(isfactor),flush=True)


if __name__=='__main__':
    run(int(sys.argv[1]),sys.argv[2]=='cubic',int(sys.argv[3]),int(sys.argv[4]))
