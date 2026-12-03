"""Longest unrestricted linear word avoiding the independently checkable local
obstructions. Prefix automaton is built without assuming periodicity. Every
outgoing edge respects face parity. A directed cycle would defeat the bound.
"""
import json
from collections import deque,Counter
from prisms import HERE
from itertools import product
alphabet=tuple(product(range(1,4),repeat=3))


def solve():
    d=json.loads((HERE/'long_strip_language.json').read_text())
    banned={tuple(map(tuple,w)) for w in d['minimal_rejected']}
    prefixes={()}
    prefixes.update((l,) for l in alphabet)
    for w in banned:
        prefixes.update(w[:i] for i in range(1,len(w)))
    root=()
    graph={root:[]}
    queue=deque([root])
    while queue:
        state=queue.popleft()
        for l in alphabet:
            if state and (sum(state[-1])+l[0])%2:continue
            trial=state+(l,)
            if any(trial[i:] in banned for i in range(len(trial))):continue
            to=next(trial[i:] for i in range(len(trial)+1) if trial[i:] in prefixes)
            graph[state].append((l,to))
            if to not in graph:
                graph[to]=[]
                queue.append(to)
    indeg=Counter(to for row in graph.values() for l,to in row)
    queue=deque(v for v in graph if not indeg[v])
    longest={root:()}
    order=[]
    while queue:
        v=queue.popleft()
        order.append(v)
        for l,to in graph[v]:
            path=longest[v]+(l,)
            if len(path)>len(longest.get(to,())):
                longest[to]=path
            indeg[to]-=1
            if not indeg[to]:queue.append(to)
    assert len(order)==len(graph),'a reachable directed cycle survives the proposed obstruction list'
    exemplar=max(longest.values(),key=len)
    result=dict(forbidden_words=len(banned),states=len(graph),transitions=sum(map(len,graph.values())),
                longest=len(exemplar),example=exemplar)
    (HERE/'open_strip_bound.json').write_text(json.dumps(result,indent=1)+'\n')
    print({k:v for k,v in result.items() if k!='example'},flush=True)
    return result


if __name__=='__main__':
    solve()
