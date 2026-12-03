"""Search one- or two-defect partial 3-trees, materializing successful derivations."""
from collections import Counter
from itertools import permutations
from time import perf_counter
import json,sys
import native_tree
from native_tree import Algebra,HERE
from tree_concrete import reorder,join
from fold import find_cycles


def run(target,cubic,cap,seconds):
    n=4
    a=Algebra(n,target,True)
    lib=native_tree.lib
    permutations4=list(permutations(range(n)))
    raw=a.star(0,(1,))
    q=lib.canon(raw,a.output)
    base=a.output.raw
    plain=[base];one=[]
    parents=[{base:('edge',q)},{}]
    t=perf_counter()

    def add(stage,s,op):
        if s in parents[stage]:
            return
        parents[stage][s]=op
        (one if stage else plain).append(s)

    def append_factor(stage,s,x,oldstage):
        q=lib.forget_order(s,x,a.output)
        add(stage,a.output.raw,('forget',oldstage,s,x,q))

    def build(stage,s):
        op=parents[stage][s]
        if op[0]=='edge':
            return reorder([{1},{0},set(),set()],permutations4[op[1]])
        if op[0]=='forget':
            _,prev,p,x,q=op
            g=build(prev,p)
            slots=list(range(n));slots[x]=len(g)
            return reorder(reorder(g+[set()],slots),permutations4[q])
        _,left,right=op
        pq=lib.join_witness(left,right,s,int(cubic))
        assert pq>=0
        p,q=divmod(pq,1000)
        g=build(stage,left)
        h=reorder(build(0,right),permutations4[p])
        return reorder(join(g,h,n,cubic),permutations4[q])

    def inspect(stage,s):
        g=build(stage,s)
        vs=[u for u,row in enumerate(g)if row]
        ids={u:i for i,u in enumerate(vs)}
        g=[set(ids[v] for v in g[u]) for u in vs]
        defects=[v for v,row in enumerate(g) if len(row)<3]
        print('explicit',len(g),'degrees',dict(Counter(map(len,g))),'defects',defects,flush=True)
        path=HERE/f'two_port_tw3_no{target}_{"cubic" if cubic else "all"}.json'
        path.write_text(json.dumps([sorted(row)for row in g]),encoding='utf8')
        for d in (4,8,16,32,64):
            if d>len(g):break
            cycle=next(find_cycles(g,d,1),None)
            print('cycle',d,cycle,flush=True)
            if d<=target:assert not cycle
            elif cycle:break

    for i,s in enumerate(plain):
        for x,d in enumerate(a.degrees(s)):
            if d==3:append_factor(0,s,x,0)
            if d==2:append_factor(1,s,x,0)
        for o in plain[:i+1]:
            for u in a.attach(s,o,cubic):
                add(0,u,('join',s,o))
    print('ordinary closure',len(plain),'seeds',len(one),flush=True)
    for i,s in enumerate(one):
        if sum(d in (1,2)for d in a.degrees(s))<=1:
            print('COMPLETABLE',i,len(one),round(perf_counter()-t,2),flush=True)
            inspect(1,s);return
        for x,d in enumerate(a.degrees(s)):
            if d==3:append_factor(1,s,x,1)
        for o in plain:
            for u in a.attach(s,o,cubic):
                add(1,u,('join',s,o))
        if i%1000==0:
            print(i,len(one),round(perf_counter()-t,2),flush=True)
        if len(one)>cap or perf_counter()-t>seconds:
            print('BUDGET LIMITED',flush=True);return
    print('EXHAUSTED',len(one),round(perf_counter()-t,2),flush=True)


if __name__=='__main__':
    run(int(sys.argv[1]),sys.argv[2]=='cubic',int(sys.argv[3]),int(sys.argv[4]))
