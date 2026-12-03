"""Independent verifier for all locally abelian covers of H15 networks.

Uses only Python's standard library, literal edges, vertex sequences,
and integer additions/multiplications. It performs no lattice reduction.
"""
from collections import Counter,deque
from itertools import combinations
import json
from pathlib import Path

EDGES=[(0,9),(0,13),(1,10),(1,14),(2,11),(2,12),(3,7),(3,9),(3,11),
       (4,8),(4,10),(4,12),(5,6),(5,7),(5,13),(6,8),(6,14),(7,13),
       (8,14),(9,11),(10,12)]
CHORDS=[(5,13),(6,8),(6,14),(7,13),(8,14),(9,11),(10,12)]
CENTRAL={(2,11),(2,12),(5,6)}
LEFT={0,3,5,7,9,11,13};RIGHT={1,4,6,8,10,12,14}
ADJ=[set() for _ in range(15)]
for a,b in EDGES:ADJ[a].add(b);ADJ[b].add(a)


def combination(rows,coeff,rank=7):
    assert len(coeff)==len(rows) and all(type(x) is int for x in coeff)
    assert all(len(row)==rank and all(type(x) is int for x in row) for row in rows)
    return tuple(sum(a*row[j] for a,row in zip(coeff,rows)) for j in range(rank))


def coedge(e,adj=ADJ,chords=CHORDS):
    """Evaluate an oriented edge on each chord's elementary circuit."""
    tr=[set(row) for row in adj]
    for a,b in chords:tr[a].remove(b);tr[b].remove(a)
    def val(a,b):
        return int((a,b)==e)-int((b,a)==e)
    res=[]
    for a,b in chords:
        stack=[(b,-1,0)]
        while stack:
            v,u,w=stack.pop()
            if v==a:break
            stack.extend((t,v,w+val(v,t)) for t in tr[v] if t!=u)
        assert v==a
        res.append(val(a,b)+w)
    return res


def verify_states(data,adj=ADJ,chords=CHORDS):
    r=len(chords)
    states=data['states'];pending=set();done=set();counts=Counter()
    def visit(i):
        assert type(i) is int and 0<=i<len(states) and i not in pending
        if i in done:return
        pending.add(i);s=states[i];R=s['basis']
        if 'edge' in s:
            e=tuple(s['edge']);assert e[1] in adj[e[0]] and e[0]<e[1]
            c=coedge(e,adj,chords);j=next(k for k,x in enumerate(c) if abs(x)==1)
            targets=[tuple(int(i==k)-int(i==j)*c[j]*c[k] for i in range(r))
                     for k in range(r) if k!=j]
            assert list(map(lambda coeff:combination(R,coeff,r),s['coeff']))==targets
            counts['leaf']+=1
        else:
            w=s['walk'];counts[len(w)]+=1;assert len(w) in (8,16,32)
            pos=[(0,)*r]
            for a,b in zip(w,w[1:]+w[:1]):
                assert 0<=a<len(adj) and b in adj[a]
                pos.append(tuple(z+int((a,b)==e)-int((b,a)==e) for z,e in zip(pos[-1],chords)))
            assert pos[-1]==combination(R,s['total'],r)
            distinct=set()
            for k,l in combinations(range(len(w)),2):
                if w[k]!=w[l]:continue
                gap=tuple(b-a for a,b in zip(pos[k],pos[l]))
                distinct.add(min(gap,tuple(-z for z in gap)))
            assert sorted(distinct)==[tuple(gap) for gap,j,coeff in s['children']]
            for gap,j,coeffs in s['children']:
                assert list(map(lambda c:combination(R+[gap],c,r),coeffs))==list(map(tuple,states[j]['basis']))
                visit(j)
        pending.remove(i);done.add(i)
    assert states[data['root']]['basis']==[]
    visit(data['root']);assert len(done)==len(states)
    return counts


def paths(adj,x,y,allowed):
    out=set()
    def dfs(v,seen):
        if v==y:out.add(len(seen)-1);return
        for z in adj[v]&allowed-seen:dfs(z,seen|{z})
    dfs(x,{x});return out


def modules():
    for x,y in EDGES:
        h=[row.copy() for row in ADJ];h[x].remove(y);h[y].remove(x)
        t={d+1 for d in paths(h,x,y,set(range(15)))}
        if (x,y) in CENTRAL:assert t==set(range(9,16))
        else:assert {6,10,11,12,13,14}<=t
    for V,x,ab in [(LEFT,0,(5,11)),(RIGHT,1,(6,12))]:
        for a in ab:assert paths(ADJ,x,a,V)==set(range(2,7))
    between={e for e in EDGES if not set(e)<=LEFT and not set(e)<=RIGHT}
    assert between==CENTRAL


if __name__=='__main__':
    assert __debug__, 'Run Python without -O so all checks execute.'
    modules()
    d=json.loads(Path(__file__).with_name('h15_checked_combinations.json').read_text())
    print(verify_states(d),'integer-certificate states verified; spectra verified.')
