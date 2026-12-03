"""Independent actual-graph check, allowing exactly one forgotten degree-two vertex."""
from collections import deque
import sys
from time import perf_counter
from verify_treewidth_three import main,canonical_key,reorder,orientations,join,contains_cycle,TARGETS


def run(cap,time_limit):
    plain=main()
    versions = [u for g in plain for u in orientations(g)]
    seen=set()
    queue=[]
    tests=0
    t=perf_counter()

    def store(graph):
        key=canonical_key(graph)
        if key in seen:
            return
        seen.add(key)
        bag,bits=key
        rows=[set(j for j in range(len(bits)) if row>>j&1) for row in bits]
        queue.append(reorder(rows,bag))

    def forget(g,v):
        bag=list(range(4))
        bag[v]=len(g)
        store(reorder(g+[set()],bag))

    for g in plain:
        for v in range(4):
            if len(g[v])==2:
                forget(g,v)
    print('exceptional seeds',len(queue),flush=True)
    for i,g in enumerate(queue):
        assert sum(len(row)==2 for row in g[4:])==1
        assert all(len(row)>=2 for row in g[4:])
        if sum(1<=len(row)<=2 for row in g[:4])<=1:
            raise AssertionError(('completed exceptional graph',g))
        for v in range(4):
            if len(g[v])>=3:
                forget(g,v)
        for other in versions:
            h=join(g,other)
            if h is not None:
                tests+=1
                if not any(contains_cycle(h,length) for length in TARGETS):
                    store(h)
        if i%50==0 or i+1==len(queue):
            print(i+1,len(queue),tests,max(map(len,queue)),round(perf_counter()-t,2),flush=True)
        if len(queue)>cap or perf_counter()-t>time_limit:
            print('BUDGET LIMITED',flush=True)
            return
    print('EXHAUSTED',len(queue),tests,flush=True)


if __name__=='__main__':
    run(10000,3000)
