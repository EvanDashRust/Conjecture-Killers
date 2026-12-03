"""Materialize a successful bounded-treewidth signature as an explicit graph."""
from itertools import permutations
from collections import defaultdict,deque
from tree_search import overlay,forget,orientations,canonical,remap,dominates,edge_mask
from tree_concrete import join,reorder
from fold import find_cycles
from pathlib import Path
import json,sys

def permcode(state,p):
    ds,fs=state
    rows=fs.items() if isinstance(fs,dict)else fs
    return tuple(ds[i]for i in p),tuple(sorted((remap(k,p),s)for k,s in rows))

def materialize(n,target,cubic):
    raw=((1,1)+(0,)*(n-2), {(((0,1),),0):2})
    state=canonical(*raw)
    perms=list(permutations(range(n)))
    p=next(p for p in perms if permcode(raw,p)==state)
    host=reorder([{1},{0}]+[set()for i in range(n-2)],p)
    graphs={state:host}
    nodes=[state];group=defaultdict(list);seen={state}
    group[state[0],edge_mask(state[1])].append(state)
    def add(raw,maker):
        if raw is None:return
        s=canonical(*raw)
        if s in seen or not max(s[0]):return
        seen.add(s)
        key=s[0],edge_mask(s[1])
        if any(dominates(o,s)for o in group[key]):return
        p=next(p for p in perms if permcode(raw,p)==s)
        graphs[s]=reorder(maker(),p)
        group[key].append(s);nodes.append(s)
    i=0
    while i<len(nodes):
        s=nodes[i];g=graphs[s]
        if all(d in (0,3) for d in s[0]):
            vs=[u for u,row in enumerate(g)if row];ids={old:new for new,old in enumerate(vs)}
            actual=[set(ids[v] for v in g[u])for u in vs]
            assert min(map(len,actual))>=3
            for d in (4,8,16,32):
                if d>target:break
                assert next(find_cycles(actual,d,1),None) is None
            print('WIN',len(actual),sorted(set(map(len,actual))),flush=True)
            print('C16 example',next(find_cycles(actual,16,1),None),flush=True)
            json.dump([sorted(row)for row in actual],(Path(__file__).parent/f'tw{n-1}_avoid{target}.json').open('w'))
            return
        for u,d in enumerate(s[0]):
            if d>=3:
                def forgotten():
                    kept=tuple(v for v in range(n)if v!=u)+(len(g),)
                    return reorder(g+[set()],kept)
                add(forget(s,u,True),forgotten)
        for j,t in enumerate(nodes[:i+1]):
            h=graphs[t]
            if cubic and sum(s[0])+sum(t[0])>3*n:continue
            for ob in orientations(t):
                def merged():
                    p=next(p for p in perms if permcode(t,p)==ob)
                    return join(g,reorder(h,p),n,cubic)
                add(overlay(s,ob,target,cubic,True),merged)
        i+=1
    print('EXHAUSTED',len(nodes),flush=True)
if __name__=='__main__':materialize(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic')
