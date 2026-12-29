"""Arithmetic and finite permission controls for the two-defect mixed cover.

The turn and short-section controls below enumerate paths on actual
small pieces. The signed-word controls test only the finite masks and
orientation rules, separately from graph realizability.
"""
from itertools import combinations, product, permutations
from collections import Counter


def ring(a,n):
    return [(a+i, a+(i+1)%n) for i in range(n)]


def network(edges):
    graph = {}
    for x,y in edges:
        assert x != y and y not in graph.setdefault(x,set())
        graph[x].add(y)
        graph.setdefault(y,set()).add(x)
    ports = sorted(x for x in graph if len(graph[x]) == 2)
    assert all(len(adj) in (2,3) for adj in graph.values())

    def paths(x,y,seen):
        if x == y:
            yield len(seen)
        else:
            for z in graph[x].difference(seen):
                yield from paths(z,y,seen | {z})
    return {pair: tuple(sorted(set(paths(*pair,{pair[0]}))))
            for pair in combinations(ports,2)}


X = ring(0,5)+[(2,5),(5,6),(6,0)]
R5 = ring(0,3)+[(1,3),(3,4),(4,5),(5,0),(2,6),(6,4)]
Y = X+ring(10,5)+[(3,10),(6,11)]
groups = {
    'Y': (Y,()),
    'Z': (X+[(u+10,v+10) for u,v in X]+[(3,13),(6,14)],()),
    'W': (Y+ring(20,5)+[(1,20),(13,22)],()),
    'L': (ring(0,3)+ring(3,5)+ring(8,5)+[(0,3),(1,8),(4,9)],(2,)),
    'B': (ring(0,5)+ring(5,5)+ring(10,3)+ring(13,3)
          +[(0,5),(1,10),(6,11),(4,13),(9,14)],(12,15))
}
turn = {'p':(2,5),'t':(3,4),'a':(2,5,6),'b':(3,4,6,7),
        'c':(3,5,6),'d':(4,5,7)}
XP = {p: next(k for k in 'abcd' if turn[k] == s)
      for p,s in network(X).items()}


def xt(a,b):
    return XP[tuple(sorted((a,b)))]


def add(*terms):
    choices = {0}
    for term in terms:
        choices = {a+b for a in choices for b in term}
    return choices


def holes():
    # Two different seam destinations must be available at the start.
    # At P,X any ordinary pair has distinct destinations. With groups,
    # the only possible double is L 6,11 against t, never high.
    extra = network(R5)
    T5=tuple(range(3,8))
    assert all(A==T5 for A in extra.values())
    assert set(extra)==set(combinations((3,5,6),2))
    assert set(turn['b']+turn['c'])<=set(T5)
    assert (xt(3,1),xt(1,5),xt(3,5))==('b','b','c')
    for row in [(2,3),T5,*turn.values(),
                *(R for edges,_ in groups.values() for R in network(edges).values())]:
        assert any(x>3 and x & (x-1)==0 for x in add(row,T5))
    table = {'T':list(combinations(range(3),2)), 'R5':list(extra),
             'P':[tuple(sorted(p)) for p in ring(0,5)],
             'X':[p for p,k in XP.items() if k in 'ab']}
    for name,(edges,thick) in groups.items():
        active = []
        for pair,values in network(edges).items():
            c = 1-sum(x in thick for x in pair)
            if c<0 or max(values)-2*min(values)-c<3:
                continue
            if name=='W' and set(pair)<={21,23,24}:
                continue
            active.append(pair)
        assert not (name=='L' and (6,11) in active)
        table[name]=active
    for name,pairs in table.items():
        data = [sum(x not in p for p in pairs) for x in set(sum(pairs,()))]
        assert min(data) >= 1
        print(name, "live normal pairs after one hole, at least",min(data))


def section(old, chord, choice):
    D = {'c':3,'b':4}[xt(old,chord)]
    other = {'p':'t','t':'p'}[choice]
    return [(old,'p'*(D-1)+'t'), (chord,choice), (old,'t'+other)]


def overlap():
    counts = Counter()
    for a,b,c,d in permutations((1,3,4,5,6),4):
        if xt(a,c) not in 'ab' or xt(a,b) not in 'bc' or xt(c,d) not in 'bc':
            continue
        for g,h in product('pt',repeat=2):
            full=set()
            for (i,U),(j,V) in product(section(a,b,g),section(c,d,h)):
                assert i!=j
                full |= add(*(turn[k] for k in U+xt(i,j)+V))
            cert = max((r-2*l,l,r) for l in full for r in full
                       if l>=4 and r-l>=5 and set(range(l,r+1))<=full)
            counts[cert] += 1
    print("joint short choices",sum(counts.values()))
    print("best slack, lower, upper", sorted(counts.items()))
    assert sum(counts.values())==112 and min(counts)[0]>=10


def flags(m,k):
    # A path has positions 0 through m. Generate necessary indexed
    # conditions only. No graph edges are inferred from these flags.
    for pos in combinations(range(1,m),k):
        for cut in range(k+1):
            for lengths in product((3,4,7),repeat=k):
                end = [s+d*(1 if i<cut else -1)
                       for i,(s,d) in enumerate(zip(pos,lengths))]
                if min(end)<0 or max(end)>m:
                    continue
                shortX={x for x,d in zip(end,lengths) if d<7}
                internal={v for s,t in zip(pos,end)
                          for v in range(min(s,t)+1,max(s,t))}
                if internal & (set(pos)|shortX) or shortX & set(pos):
                    continue
                yield tuple(zip(pos,end,lengths)), shortX


def positions():
    counts = Counter()
    for m in range(4,20):
        for k in (1,2,3):
            for word,shortX in flags(m,k):
                counts['words'] += 1
                # After reversal, every indexed permission still uses
                # the same sites, its orientation reverses, and all
                # right-looking tags precede the left-looking ones.
                rev = [(m-s,m-t,d) for s,t,d in word[::-1]]
                side = [s>t for s,t,d in rev]
                assert side == sorted(side)
                # When a final old t is removed on a pure-P suffix, no
                # earlier permission needs its successor.
                last = word[-1][0]
                if last<=m-2 and max(shortX|{-1})<last:
                    assert all(end<=last for s,end,d in word[:-1])
                    counts['rotation'] += 1
                # An old t that survives on a good suffix is long or
                # borrows to the left at or before its pivot.
                for pivot in range(m-1):
                    sections = sorted((min(s,t),max(s,t)) for s,t,d in word
                                      if d<7 and min(s,t)>pivot)
                    assert all(b<=c for (a,b),(c,d) in zip(sections,sections[1:]))
                    if any(v==m for u,v in sections):
                        counts['ends at X'] += 1
                    if any(b==c for (a,b),(c,d) in zip(sections,sections[1:])):
                        counts['joint section'] += 1

                    paid = [s for s,t,d in word
                            if s>pivot and (d==7 or t<=pivot)]
                    for a,b in zip(paid,paid[1:]):
                        lengthy = any(d==7 and min(s,t)>=a and max(s,t)<=b
                                      for s,t,d in word)
                        assert lengthy
                    if len(paid)>1:
                        counts['separated'] += 1
                    for s,t,d in word:
                        if d<7:
                            continue
                        for a,b in sections:
                            assert min(s,t)>=b or max(s,t)<=a
    print("index checks",sorted(counts.items()))
    assert all(counts[key]>0 for key in ('ends at X','joint section',
                                         'rotation','separated'))


if __name__ == '__main__':
    holes()
    overlap()
    positions()
