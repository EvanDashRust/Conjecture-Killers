"""Verify the two-gap selection on exact small integer intervals and a physical example."""

import argparse
from fractions import Fraction
from itertools import combinations_with_replacement
import json
from pathlib import Path


def powers(upper):
    return [1<<k for k in range(2,upper.bit_length())]


def audit(pieces):
    a=sum(z[0] for z in pieces)
    b=sum(z[1] for z in pieces)
    k=max(z[0] for z in pieces)
    slack=b-2*a
    if slack<=0 or slack<3*(k-1):
        return None
    d=1<<(a-1).bit_length()
    pows=powers(2*b)
    missed=[q for q in range(2,b+1) if not any(a+q<=p<=b+q for p in pows)]
    caps=[q for q in missed if q&(q-1)==0]
    if not caps:
        return False
    assert len(caps)==1
    p=caps[0]
    u,v=d-a,2*d-b
    x=p-u
    assert 0<x and 3*x<a-slack
    chosen=[]
    for item in sorted(pieces,key=lambda z:Fraction(z[1],z[0])):
        chosen.append(item)
        if sum(z[0] for z in chosen)>=x:
            break
    aa=sum(z[0] for z in chosen)
    bb=sum(z[1] for z in chosen)
    assert 0<len(chosen)<len(pieces) and x<=aa<=bb<=2*x+slack
    for q in range(2,b+1):
        if any(aa+q<=z<=bb+q for z in pows):
            assert a<=d-q<=b or a<=2*d-q<=b
    return True


def add_arm(graph,a,b,length):
    for _ in range(length-1):
        i=len(graph)
        graph.append({a})
        graph[a].add(i)
        a=i
    assert a!=b and b not in graph[a]
    graph[a].add(b)
    graph[b].add(a)


def paths(graph,a,b,used=frozenset()):
    if a==b:
        yield 0
        return
    used=used|{a}
    for w in graph[a]-used:
        yield from (1+n for n in paths(graph,w,b,used))


def physical():
    g=[set() for _ in range(4)]
    add_arm(g,0,2,1)
    add_arm(g,2,1,1)
    add_arm(g,2,1,5)
    add_arm(g,0,3,1)
    add_arm(g,3,1,2)
    add_arm(g,3,1,4)
    add_arm(g,0,1,4)
    q=[set(),set()]
    add_arm(q,0,1,31)
    add_arm(q,0,1,89)
    counts={}
    for name,h in [('donor',g),('opposite',q)]:
        spectrum=sorted({1+v for v in paths(h,0,1)})
        lengths=set()
        for u,row in enumerate(h):
            for v in sorted(row):
                if v<=u:
                    continue
                h[u].remove(v)
                h[v].remove(u)
                lengths.update(1+n for n in paths(h,u,v))
                h[u].add(v)
                h[v].add(u)
        assert not lengths.intersection(powers(len(h)))
        counts[name]=dict(order=len(h),charge=spectrum,internal_cycles=sorted(lengths),
                          edges=[[u,v] for u,row in enumerate(h) for v in sorted(row) if u<v])
    assert counts['donor']['charge']==list(range(3,8))
    assert counts['opposite']['charge']==[32,90]
    for r in (13,3):
        s={0}
        for _ in range(r):
            s={x+y for x in s for y in counts['donor']['charge']}
        total={x+y for x in s for y in counts['opposite']['charge']}
        assert not total.intersection(powers(max(total)))
        degree_two=r*sum(len(row)==2 for row in g[2:])+sum(len(row)==2 for row in q[2:])
        counts[str(r)]=dict(order=r*len(g)+len(q),degree_two=degree_two,
                            winding_ranges=[[min(s)+y,max(s)+y] for y in counts['opposite']['charge']])
    return counts


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',type=Path)
    args=parser.parse_args()
    types=[(a,b) for a in range(2,5) for b in range(a,2*a+3)]
    checked=selected=0
    for n in range(1,5):
        for pieces in combinations_with_replacement(types,n):
            result=audit(pieces)
            if result is not None:
                checked+=1
                selected+=result
    for a,b in types:
        for n in range(5,81):
            result=audit([(a,b)]*n)
            if result is not None:
                checked+=1
                selected+=result
    data=dict(eligible=checked,proper_subchain_cases=selected,cap_cases=checked-selected,
              physical=physical())
    if args.check:
        assert data==json.loads(args.check.read_text())
        print(f"Verified {checked} parameter lists, including {selected} proper selections; literal donor and opposite paths checked.")
    else:
        print(json.dumps(data,indent=2))


if __name__=='__main__':
    main()
