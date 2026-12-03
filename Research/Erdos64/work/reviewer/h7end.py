"""Small bridge-end blocks for the all-H7A abelian-cover reduction."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import json


def cycles(g):
    for s in range(len(g)):
        stack=[(s,)]
        while stack:
            p=stack.pop();v=p[-1]
            for u in g[v]:
                if u==s and len(p)>=3 and p[1]<p[-1]:yield p
                elif u>s and u not in p:stack.append(p+(u,))


def clean_witness(g,S,table):
    for C in cycles(g):
        if set(C)&set(S):continue
        for root in S:
            q=[(root,(root,))];seen={root}|set(S)
            for u,path in q:
                for w in g[u]-seen:
                    seen.add(w)
                    if w in C:
                        row=table[f'{len(C)},{len(path)-1}']
                        if row['direct'] and not row['pairBad']:return C,path+(w,)
                    else:q.append((w,path+(w,)))


def strong_pass(g,active):
    a,b=active
    return any(all(v==p or v==q for v in g[a]&g[b]) for p in g[a] for q in g[b])


def graph6(raw):
    n=ord(raw[0])-63
    enc=[(ord(c)-63)>>j&1 for c in raw[1:] for j in range(5,-1,-1)]
    g=[set() for _ in range(n)];i=0
    for v in range(n):
        for w in range(v):
            if enc[i]:g[v].add(w);g[w].add(v)
            i+=1
    return g


def violations(g,S):
    for root in S:
        stack=[(root,-1,0)]
        while stack:
            v,prev,d=stack.pop()
            if d and v in S:
                if d in (1,3,5,6,7):return d
                continue
            if d<7:
                stack.extend((w,v,d+1) for w in g[v] if w!=prev)
    return 0


def scan(n,t):
    counts=Counter(); examples=[]
    for text in Path(__file__).with_name(f'h7end{n}.g6').read_text().splitlines():
        g=graph6(text);z,=[j for j,adj in enumerate(g) if len(adj)==2];assert all(len(g[j])==3 for j in range(n) if j!=z)
        counts['graphs']+=1
        for S in combinations(range(n),t):
            counts['configurations']+=1
            v=violations(g,S)
            if v:counts[f'bad_{v}']+=1
            else:
                counts['survivors']+=1;counts['z active' if z in S else 'z ordinary']+=1
                examples.append((text,S,z))
    print(n,t,dict(counts),examples[:3]);return examples


if __name__=='__main__':
    scan(5,1);rows=scan(13,2)
    tables=json.loads((Path(__file__).resolve().parents[1]/'constructions'/'h7_active_clean_ring.json').read_text())
    hist=Counter()
    for raw,S,z in rows:
        g=graph6(raw)
        if not strong_pass(g,S):hist['strong']+=1;continue
        witness=clean_witness(g,S,tables)
        if witness:hist[f'clean ring {len(witness[0])}, distance {len(witness[1])-1}']+=1
        else:hist['remains']+=1;print('remains',raw,S,z)
    print(dict(hist))
