"""Finite tests for the unary chain reduction in odd_core_order.md.
Uses the physical strand and path routines of check_odd_slot.py.
Only the local D and W restrictions and physical cycle exclusions are
tested. All residues on the abstract holes are separate metadata.
"""
from check_odd_slot import System, WORDS, paths, trees, is_power
from itertools import product
from collections import Counter
from typing import NamedTuple


def clean(n,links):
    # Reject one literal assignment by a cycle through a just installed
    # strand. Named vertices always precede the open strand sites.
    w=System(n)
    for x,y,s in links:
        if any(is_power(c+len(s)+1) for c in paths(w.g,x)[y]):
            return False
        w.insert(x,y,s)
    return w.compatible()


class Node(NamedTuple):
    cost: int             # through residue, relative to the original odd prime
    hole: int             # cost of the continuing link at that prime
    left: int             # entrance potential difference, longitudinal modulus
    right: int            # leaving potential difference
    links: tuple
    rigid: bool


def nodes(d):
    out=[]
    for p in range(1,6):
        if (2*p)%d==0:
            for w in WORDS[p]:
                out.append(Node(p,p,p,p,((0,1,w),),False))
    if d==4:
        for p,q in ((2,4),(4,2)):
            for w in System(4).scan([(0,2,[p]),(0,3,[p]),(1,2,[q]),(1,3,[q])]):
                out.append(Node(6,0,p-q,0,tuple(w.strands),True))
    return out


def realize(items,strips):
    # Islands 0,1 start the strip. A positive flank moves its port,
    # while price zero identifies two successive names. Only physical
    # edges of the entry and flanks are ever installed.
    m=2
    end=[0,1]
    links=[]
    for j,part in enumerate(items):
        label=end.copy()
        if part.rigid:
            label += [m,m+1]
            end=[m,m+1]
            m+=2
        for u,v,word in part.links:
            links.append((label[u],label[v],word))
        if j<len(strips):
            for i,w in enumerate(strips[j]):
                if w is not None:
                    links.append((end[i],m,w))
                    end[i]=m
                    m+=1
    return clean(m,links)


def flanks(n):
    # None is a length-zero identification. '' is a bare edge.
    return [None] if n==0 else WORDS[n]


def moving(q,d):
    entries=nodes(d)
    adj=[]
    for u,v in product(entries,repeat=2):
        for a,b in product(range(6),repeat=2):
            if not (a+b or u.rigid or v.rigid):
                continue
            if (u.hole-v.cost-a-b)%q:
                continue
            if (u.right+a-b-v.left)%d:
                continue
            for f in product(flanks(a),flanks(b)):
                if realize((u,v),[f]):
                    adj.append((u,v,f))
    attempts=0
    for u,v,f in adj:
        for w,z,h in adj:
            if v==w:
                attempts+=1
                assert not realize((u,v,z),[f,h]),(q,d,u,v,z,f,h)
    print("motion",q,d,"entries",len(entries),"pairs",len(adj),
          "chains tried",attempts,"survive 0")

def stationary(q):
    # Single band with the hole incident with x. Other x arms are bare.
    answers=Counter()
    for t in [[(0,1)]]+(list(trees()) if q==3 else []):
        n=len(t)+1
        x,y=n,n+1
        degree=[sum(i in edge for edge in t) for i in range(n)]
        W=System(n+2)
        for _ in W.scan([(i,j,[q]) for i,j in t]):
            for hole in range(n):
                for assignment in product(range(4),repeat=n):
                    a=[i for i,c in enumerate(assignment) if c&1]
                    b=[i for i,c in enumerate(assignment) if c&2]
                    if hole not in a or len(a)<2 or len(b)<2:
                        continue
                    if any(degree[i]+v.bit_count()<3 for i,v in enumerate(assignment)):
                        continue
                    for _ in W.scan([(x,j,[1]) for j in a if j!=hole]):
                        for r in range(1,q+1):
                            for _ in W.scan([(y,j,range(r,6,q)) for j in b]):
                                # Omit x when testing actual moving-end prices.
                                g=[z-{x} for z in W.g]
                                g[x]=set()
                                costs=paths(g,hole)[y]
                                assert any((b-a)%4 for a,b in product(costs,repeat=2)),(
                                    t,hole,assignment,W.strands,costs)
                                answers[tuple(sorted(costs))]+=1
    print("persistent single band",q,"assignments",sum(answers.values()),
          "different price lists",sorted(answers))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for p in (3,5):
        stationary(p)
    for d in (3,4,5):
        for p in (3,5,7,11,13,17):
            moving(p,d)
    print("PASS. Finite cases only.")
